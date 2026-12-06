#!/bin/sh
# BloomInstall: preparación experimental. No instala BloomBox.
set -eu

case "$0" in
  */*) folder=${0%/*} ;;
  *) folder=. ;;
esac
helper="$folder/preparar_bloombox.py"
docs="$HOME/Documents"
siboot_home="$docs/.siboot"
official="https://raw.githubusercontent.com/FrizzleM/siboot/234ca6bfa0e001f75dc13c7eec158ed38e82b18c"

if [ "${TERM_PROGRAM:-}" != "a-Shell" ] || [ ! -d "$docs" ]; then
  printf '%s\n' 'Ejecuta este comando dentro de a-Shell mini.' >&2
  exit 1
fi
if [ -n "${SIBOOT_HOME:-}" ] || [ -L "$siboot_home" ] || [ -L "$docs/bin" ]; then
  printf '%s\n' 'No se admite una ubicación personalizada de siboot.' >&2
  exit 1
fi
if [ ! -f "$helper" ]; then
  printf '%s\n' 'Falta preparar_bloombox.py en la misma carpeta.' >&2
  exit 1
fi

if [ -f "$siboot_home/app/current" ]; then
  printf '%s\n' 'siboot ya está instalado. No se reinstalará.'
elif [ -e "$siboot_home/app" ] || [ -L "$siboot_home/app" ] ||
     [ -e "$docs/bin/siboot" ] || [ -L "$docs/bin/siboot" ]; then
  printf '%s\n' 'Hay una instalación incompleta de siboot. No se reemplazó nada.' >&2
  exit 1
else
  # Do not overwrite files from another attempt.
  work="$docs/.bloominstall-demo-bootstrap"
  if ! mkdir "$work"; then
    printf '%s\n' 'Ya existe una carpeta de preparación. No se modificó.' >&2
    exit 1
  fi
  boot="$work/install.sh"
  cleanup() { rm -f "$boot"; rmdir "$work"; }
  trap cleanup EXIT
  printf '%s\n' 'Descargando el instalador original de siboot de FrizzleM.'
  curl --fail --silent --show-error --location --proto '=https' \
       --proto-redir '=https' --max-time 35 --max-filesize 65536 \
       "$official/ashell/install.sh" -o "$boot"
  python3 "$helper" --verificar-bootstrap "$boot"
  SIBOOT_NO_START=1 SIBOOT_BASE="$official" dash "$boot"
fi

# The helper verifies the actual installed archive even if the bootstrap gave
# a false success status, then adds the source and opens the original interface on the BloomBox card.
python3 "$helper" --ficha
