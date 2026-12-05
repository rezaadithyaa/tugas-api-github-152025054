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

import requests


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


def tampilkan_profil(data):
    print(f"Username     : {data.get('login')}")
    print(f"Nama         : {data.get('name') or '-'}")
    print(f"Public Repos : {data.get('public_repos')}")
    print(f"Followers    : {data.get('followers')}")
    print(f"Following    : {data.get('following')}")
    print(f"Dibuat pada  : {data.get('created_at')}")


# Uji coba sementara (hapus di tahap akhir)
if __name__ == "__main__":
    user = ambil_user("rezaadithyaa")
    if user:
        tampilkan_profil(user)
    else:
        print("User tidak ditemukan")