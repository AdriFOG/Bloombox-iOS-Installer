"""Browser-level checks for the private BloomBox first-install prototype."""
import functools
import importlib.util
import os
import shutil
import sys
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

web = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("reference", web.parent / "bloominstall/bloominstall.py")
reference = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


def test(official):
    with official.open("rb") as stream:
        reference.verify_stream(stream)
    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(web))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, tempfile.TemporaryDirectory() as tmp:
        origin = f"http://127.0.0.1:{server.server_port}"
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
                page = browser.new_page(viewport={"width": 390, "height": 844})
                requests = []
                page.on("request", lambda req: requests.append((req.method, req.url)))
                page.goto(origin)
                picker = page.locator("#ipa")
                button = page.get_by_role("button", name="Confirmar y verificar")
                status = page.get_by_role("status")
                expect(button).to_be_disabled()
                expect(page.get_by_role("link")).to_have_attribute("href", reference.ASSET)
                assert page.evaluate("expectedBytes") == reference.SIZE
                assert page.evaluate("expectedSHA256") == reference.SHA256
                picker.set_input_files(official)
                expect(status).to_be_empty()
                button.click()
                expect(status).to_contain_text("IPA oficial verificada.", timeout=30000)
                expect(status).to_contain_text("BloomBox no se ha instalado.")
                altered = Path(tmp) / "alterada.ipa"
                shutil.copyfile(official, altered)
                with altered.open("r+b") as f:
                    first = f.read(1)[0]
                    f.seek(0)
                    f.write(bytes([first ^ 1]))
                picker.set_input_files(altered)
                expect(status).to_be_empty()
                button.click()
                expect(status).to_contain_text("SHA-256 difiere", timeout=30000)
                small = Path(tmp) / "corta.ipa"
                small.write_bytes(b"wrong")
                picker.set_input_files(small)
                button.click()
                expect(status).to_contain_text("tamaño difiere")
                picker.set_input_files([])
                expect(button).to_be_disabled()
                # Delay the first read until the selection changes.
                page.evaluate("""() => {
                    const original = File.prototype.arrayBuffer;
                    let completed;
                    window.readFinished = new Promise(resolve => { completed = resolve; });
                    File.prototype.arrayBuffer = async function() {
                        await new Promise(done => window.finishRead = done);
                        const result = await original.call(this);
                        setTimeout(completed, 0);
                        return result;
                    };
                }""")
                picker.set_input_files(official)
                button.click()
                expect(status).to_contain_text("Verificando")
                picker.set_input_files(small)
                button.click()
                page.evaluate("window.finishRead()")
                page.evaluate("window.readFinished")
                expect(status).to_contain_text("tamaño difiere")
                assert all(method == "GET" and url.startswith(origin + "/") for method, url in requests)
                browser.close()
        finally:
            server.shutdown()
            thread.join()
    print("PASS: reference, consent, official IPA, mismatched size/digest, reset, selection change and local-only requests")


if __name__ == "__main__":
    test(Path(sys.argv[1]).resolve())
