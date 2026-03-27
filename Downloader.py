import urllib.request
import urllib.error
import os


class Downloader:
    def __init__(self, server_url_format, destination_folder):
        self.server_url_format = server_url_format
        self.destination_folder = destination_folder

        os.makedirs(self.destination_folder, exist_ok=True)

        self.messages = ""

    def download_file(self, name):
        file_name = self.server_url_format + name + ".zip"  # extensão na URL
        file_path = os.path.join(self.destination_folder, f"{name}.zip")

        try:
            with urllib.request.urlopen(file_name) as response:
                if response.status != 200:
                    raise RuntimeError(f"Servidor retornou status {response.status} para '{file_name}'.\n")
                with open(file_path, 'wb') as f:
                    f.write(response.read())
            self.messages += "Arquivo baixado com sucesso.\n"
            return file_path
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"Erro HTTP {e.code} ao acessar '{file_name}'.\n") from e
        except urllib.error.URLError as e:
            raise RuntimeError(f"Falha de conexão: {e.reason}\n") from e