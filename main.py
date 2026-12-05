import requests

def ambil_user(username):
    url = "https://api.github.com/users/" + username
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    print(f"Gagal mengambil data (Status: {respons.status_code})")
    return None

data_user = ambil_user("rezaadithyaa")

if data_user:
    print(data_user["login"])



def ambil_user(username):
    url = "https://api.github.com/users/" + username
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None


# Uji coba sementara (hapus di tahap akhir)
if __name__ == "__main__":
    repos = ambil_repo("rezaadithyaa")
    print(f"Jumlah repo terambil: {len(repos)}" if repos is not None else "Gagal mengambil repo")