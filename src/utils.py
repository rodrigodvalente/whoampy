import subprocess
import requests
import socket
from prettytable import PrettyTable

def is_tor_enabled():
  output = subprocess.run(
    ["systemctl", "is-active", "tor"],
    capture_output=True,
    text=True
  )

  result = output.stdout.strip()

  is_enabled = True if result == "active" else False
  
  return is_enabled

def is_port_active():
  sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  resultado = sock.connect_ex(("127.0.0.1", 9050))

  sock.close()

  if resultado == 0 :
    return True
  else:
    return False
  
def test_api(url):
  response = requests.get(url)

  status = response.status_code

  if status == 200:
    return True
  else:
     return False

def get_public_ip():
  url = "https://api.ipify.org?format=json"

  response = requests.get(url)

  return response.json()

def get_public_ip_tor():
  url = "https://api.ipify.org?format=json"

  proxies = {
    "http": "socks5h://127.0.0.1:9050",
    "https": "socks5h://127.0.0.1:9050"
  }

  response = requests.get(url, proxies=proxies)

  return response.json()

def get_ip_information(ip):
  url = f"http://ip-api.com/json/{ip['ip']}?fields=1180177"

  response = requests.get(url)

  return response.json()

def get_dns():
  url = "http://edns.ip-api.com/json"

  response = requests.get(url)

  return response.json()

def get_dns_tor():
  url = "http://edns.ip-api.com/json"

  proxies = {
    "http": "socks5h://127.0.0.1:9050",
    "https": "socks5h://127.0.0.1:9050"
  }

  response = requests.get(url, proxies=proxies)

  return response.json()