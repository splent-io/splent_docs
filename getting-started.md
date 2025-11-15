---
layout: default
title: Getting started
nav_order: 2
---

# Getting started
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Workspace

SPLENT no es un único repositorio, sino un ecosistema formado por varios componentes: el framework, la CLI y el entorno Docker.
Para que todo funcione de forma coherente, es necesario tener un único directorio raíz donde se colocan todos los repositorios y donde vivirán también los productos y las features que vayas creando.

Ese directorio raíz es el `workspace`.

Primero créalo:

```
mkdir splent_workspace
cd splent_workspace
```

## Linux environment

SPLENT está concebido para ejecutarse en un entorno Linux real.
La CLI, los contenedores, las rutas internas y la integración con Docker están diseñadas para comportarse de forma predecible únicamente en sistemas Linux.

Si trabajas en Windows o macOS, lo más estable es crear una máquina virtual Linux dentro del propio workspace para asegurar que SPLENT funciona como debe. La forma más sencilla de conseguirlo es con Vagrant.

Coloca este `Vagrantfile` en la raíz del workspace:

```
Vagrant.configure("2") do |config|
  config.vm.box = "ubuntu/jammy64"
  config.vm.hostname = "splent-dev"
  config.vm.network "public_network"
  config.vm.synced_folder ".", "/workspace"
  config.vm.provider "virtualbox" do |vb|
    vb.customize ["modifyvm", :id, "--memory", "4096"]
    vb.customize ["modifyvm", :id, "--cpus", "2"]
  end
  if File.exist?(File.expand_path("~/.ssh/id_rsa"))
    config.vm.provision "file",
      source: "~/.ssh/id_rsa",
      destination: "/home/vagrant/.ssh/id_rsa"
    config.vm.provision "file",
      source: "~/.ssh/id_rsa.pub",
      destination: "/home/vagrant/.ssh/id_rsa.pub"
  end
  if File.exist?(File.expand_path("~/.gitconfig"))
    config.vm.provision "file",
      source: "~/.gitconfig",
      destination: "/home/vagrant/.gitconfig"
  end
  config.vm.provision "shell", inline: <<-SHELL
    set -e
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -y
    apt-get install -y ca-certificates curl gnupg lsb-release build-essential
    install -m 0755 -d /etc/apt/keyrings
    curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
      > /etc/apt/keyrings/docker.asc
    chmod a+r /etc/apt/keyrings/docker.asc
    echo "deb [arch=$(dpkg --print-architecture) \
      signed-by=/etc/apt/keyrings/docker.asc] \
      https://download.docker.com/linux/ubuntu \
      $(lsb_release -cs) stable" \
      > /etc/apt/sources.list.d/docker.list
    apt-get update -y
    apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
    usermod -aG docker vagrant
    if [ -f /home/vagrant/.ssh/id_rsa ]; then
      chmod 600 /home/vagrant/.ssh/id_rsa
      chmod 644 /home/vagrant/.ssh/id_rsa.pub
      chown vagrant:vagrant /home/vagrant/.ssh/id_rsa*
    fi
    mkdir -p /home/vagrant/.ssh
    cat <<'EOF' > /home/vagrant/.ssh/config
Host github.com
    IdentityFile ~/.ssh/id_rsa
    IdentitiesOnly yes
EOF
    chmod 600 /home/vagrant/.ssh/config
    chown vagrant:vagrant /home/vagrant/.ssh/config
    cat <<'EOF' > /home/vagrant/.bashrc_workspace
# Entrar en /workspace al usar vagrant ssh
if [ -d /workspace ]; then
  cd /workspace
fi
EOF
    echo 'source ~/.bashrc_workspace' >> /home/vagrant/.bashrc
    chown vagrant:vagrant /home/vagrant/.bashrc_workspace
    echo "✔ SPLENT VM lista con Docker + GitHub + workspace."
  SHELL
end
```

Una vez tengas el `Vagrantfile` en la raíz del workspace, levanta la máquina y accede a ella:

```
vagrant up
vagrant ssh
```

Esta máquina ya está preparada para trabajar con SPLENT, con Docker y con tu configuración de Git.

## Clone SPLENT repositories

SPLENT está dividido en tres repositorios independientes. Cada uno cumple un rol distinto dentro del ecosistema, y todos deben estar presentes en el workspace para que la CLI, el framework y el entorno Docker funcionen correctamente.

Clónalos dentro del workspace:

```
git clone https://github.com/diverso-lab/splent_framework.git
git clone https://github.com/diverso-lab/splent_cli.git
git clone https://github.com/diverso-lab/splent_docker.git
```

Una vez clonados, tu workspace tendrá esta estructura mínima:

```
splent_workspace/
  splent_framework/
  splent_cli/
  splent_docker/
```

## Levantar entorno Docker

El ecosistema SPLENT utiliza un entorno Docker propio para ejecutar la CLI y los productos de forma aislada y consistente.
Para activarlo por primera vez, entra en el repositorio `splent_docker` y ejecuta:

```
cd splent_docker
make setup
```

Estas acciones levantan todo el ecosistema SPLENT en Docker y nos sitúe en la CLI. Una vez dentro, verás un prompt similar a:

```
(detached) /workspace$
```

En ese punto ya estás trabajando dentro del entorno oficial de SPLENT, con Python, Docker y todas las rutas configuradas correctamente. Desde ahí podrás crear productos, features y ejecutar cualquier comando de SPLENT.

## Crear un producto como ejemplo

Cuando entras por primera vez en la CLI de SPLENT, verás que aparece en modo `detached`.
Esto simplemente significa que la CLI no está asociada todavía a ningún producto dentro del workspace.

Para crear un producto de prueba llamado `sample_splent_app`, ejecuta:

```
splent product:create sample_splent_app
```

Este comando genera el scaffolding básico del producto dentro del workspace:

- Estructura de carpetas estándar
- Archivo `pyproject.toml` del producto
- Plantillas iniciales
- Registro vacío de features
- Configuración mínima para que el producto pueda ejecutarse

Una vez creado, debes indicarle a la CLI que ese será el producto activo:

```
splent product:select sample_splent_app
```

A partir de ese momento, el prompt cambiará y reflejará que estás trabajando dentro del producto:

```
(sample_splent_app) /workspace$
```

Todo lo que hagas con la CLI (crear features, configurar el producto, generar builds, etc.) se aplicará ahora a `sample_splent_app`. Si quieres cambiar de producto en el futuro, solo necesitas volver a usar `splent product:select <product_name>`.