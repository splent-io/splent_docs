# _plugins/command_index.rb
# Builds the data behind the alphabetical command index (/cli/commands).
#
# The index is computed from the CLI reference pages on every build, so a
# command page added, renamed or removed shows up there without anyone
# editing a list by hand.
#
# A page under splent_cli/ documents a command when
#   * its front matter declares `command:` (one name, or a list when the page
#     covers several, e.g. locust and locust:stop), or
#   * its title is the command itself, like `feature:add` or `make setup`.
# Section pages (has_children) and concept pages, whose titles are prose,
# document no command. tests/test_command_index.py applies the same rule.
#
# Each entry's summary is the page's lead, the first paragraph under its
# heading. A link in it to an anchor of its own page (#the-neutral-app) is
# made to point at that page, since on the index it would point at the index.
#
# The result lands in site.data.command_index:
#   commands      splent commands grouped by initial, [{letter, commands}]
#   make_targets  the workspace make targets, sorted
#   count         how many splent commands there are

module SplentDocs
  class CommandIndex < Jekyll::Generator
    safe true
    priority :low

    COMMAND_TITLE = /\A[a-z][a-z-]*(?::[a-z-]+)+\z/
    MAKE_TITLE = /\Amake [a-z-]+\z/

    def generate(site)
      entries = []
      claimed = {}

      site.pages.each do |page|
        next unless page.relative_path.start_with?("splent_cli/")
        next if page.data["has_children"]

        summary = lead(page.content, page.url)
        names(page).each do |name|
          if claimed.key?(name)
            Jekyll.logger.warn "Command index:",
                               "#{name} is claimed by #{claimed[name]} and #{page.relative_path}"
            next
          end
          claimed[name] = page.relative_path
          entries << { "name" => name, "url" => page.url, "summary" => summary }
        end
      end

      make_targets, commands = entries.sort_by { |e| e["name"] }
                                      .partition { |e| e["name"].start_with?("make ") }

      site.data["command_index"] = {
        "commands" => commands.group_by { |e| e["name"][0].upcase }
                              .map { |letter, group| { "letter" => letter, "commands" => group } },
        "make_targets" => make_targets,
        "count" => commands.size,
      }
    end

    private

    def names(page)
      declared = page.data["command"]
      return Array(declared).map(&:to_s) if declared

      title = page.data["title"].to_s
      title.match?(COMMAND_TITLE) || title.match?(MAKE_TITLE) ? [title] : []
    end

    # The first paragraph after the page's `# heading`, skipping the kramdown
    # attribute lines ({: .no_toc }), the table of contents block, rules and
    # the `## Introduction` heading that may come before it. Pipes are escaped
    # so the summary can sit in a table cell, and a link to an anchor of the
    # page gets the page's URL in front.
    def lead(content, url)
      lines = content.lines.map(&:rstrip)
      start = lines.index { |l| l.start_with?("# ") }
      return "" unless start

      rest = lines[(start + 1)..].drop_while { |l| skipped_before_lead?(l) }
      paragraph = rest.take_while { |l| !l.empty? && !l.start_with?("{:") && l != "---" }
      paragraph.join(" ").gsub("|", "\\|").gsub("](#") { "](#{url}#" }
    end

    def skipped_before_lead?(line)
      line.empty? || line.start_with?("{:") || line.start_with?("## ") ||
        line == "---" || line.match?(/\A1\. TOC\z/)
    end
  end
end
