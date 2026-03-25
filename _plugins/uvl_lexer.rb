# _plugins/uvl_lexer.rb
# Custom Rouge lexer for UVL (Universal Variability Language) as used by SPLENT.
# Supports: feature blocks, mandatory/optional groups, attribute annotations, constraints.

require "rouge"

module Rouge
  module Lexers
    class UVL < RegexLexer
      title "UVL"
      desc "Universal Variability Language (SPLENT dialect)"
      tag "uvl"
      filenames "*.uvl"

      # ── token aliases ────────────────────────────────────────────────────────
      KEYWORDS   = %w[features mandatory optional constraints or alternative].freeze
      ATTR_KEYS  = %w[org package].freeze

      state :root do
        # whitespace
        rule %r/\s+/, Text::Whitespace

        # single-line comments
        rule %r|//.*$|, Comment::Single

        # implication operator =>
        rule %r/=>/, Operator

        # punctuation
        rule %r/[{},]/, Punctuation

        # string literals (single-quoted)
        rule %r/'[^']*'/, Str::Single

        # keywords
        rule %r/\b(?:#{KEYWORDS.join("|")})\b/, Keyword

        # attribute keys (org, package) inside annotation blocks
        rule %r/\b(?:#{ATTR_KEYS.join("|")})\b(?=\s*')/, Name::Attribute

        # identifiers
        rule %r/[A-Za-z_][A-Za-z0-9_]*/, Name

        # catch-all
        rule %r/./, Text
      end
    end
  end
end
