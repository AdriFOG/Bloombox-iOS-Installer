#!/usr/bin/env python3
"""BloomInstall: original first-install preflight. It never installs an IPA."""
import argparse
import hashlib
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

VERSION = "4.2.0"
SIZE = 70_602_261
SHA256 = "4b00a5dae2eeb10c842b74bb925ae779f375b697b48ee55f60fb304c9b1ddfab"
ASSET = ("https://github.com/AdriFOG/Bloombox-iOS/releases/download/"
         "v4.2.0/BloomBox-SideStore-unsigned.ipa")
ASSET_HOST = "release-assets.githubusercontent.com"


class OfficialAssetRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlsplit(newurl)
        if (target.scheme, target.netloc) != ("https", ASSET_HOST):
            raise ValueError("GitHub redirigió a un destino no previsto.")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def verify_stream(stream, expected_size=SIZE, expected_sha=SHA256):
    digest = hashlib.sha256()
    total = 0
    while True:
        chunk = stream.read(1024 * 1024)
        if not chunk:
            break
        total += len(chunk)
        if total > expected_size:
            raise ValueError("El archivo supera el tamaño de la versión oficial.")
        digest.update(chunk)
    if total != expected_size or digest.hexdigest() != expected_sha:
        raise ValueError("El archivo no coincide con la versión oficial.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--verify", type=Path, metavar="IPA",
                         help="verifica un archivo local")
    options.add_argument("--verify-online", action="store_true",
                         help="verifica la descarga oficial (70.6 MB); no la guarda")
    args = parser.parse_args()
    print(f"BloomInstall | BloomBox {VERSION}")
    try:
        if args.verify is not None:
            with args.verify.open("rb") as stream:
                verify_stream(stream)
        elif args.verify_online:
            request = Request(ASSET, headers={"User-Agent": "BloomInstall/0.1"})
            with build_opener(OfficialAssetRedirect()).open(request, timeout=25) as stream:
                verify_stream(stream)
        else:
            parser.print_help()
            print("\nEsta versión no instala apps ni solicita una cuenta Apple.")
            return 0
    except (OSError, ValueError) as exc:
        parser.exit(1, f"No se pudo verificar BloomBox: {exc}\n")

    print("Tamaño y SHA-256 coinciden con la IPA oficial.")
    print("Esta IPA está sin firmar. No se ha iniciado ninguna instalación.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
