import menu
import utils
import os
from prettytable import PrettyTable


def main():
  print(menu.menu_art)
  
  while True:
    
    try:
      menu_option = int(input("\n1 - Start TOR\n2 - Track me (IP, DNS, Geolocalization)\n3 - Stop TOR\n99 - Quit program\n\nChoose an option:"))
      
      match menu_option:
        
        case 1:
          tor_enabled = utils.is_tor_enabled()

          if tor_enabled:
            print("\nTOR is already active!")
          else:
            try:
              os.system("systemctl start tor")
              is_enabled = utils.is_tor_enabled()

              if is_enabled:
                print("\nTOR has been enabled successfully")
              else:
                print("\nTOR is not enabled")
            except:
              print("\nUnable to start TOR")

        case 2:
          geo_api_url = "http://ip-api.com/json/8.8.8.8"
          ip_api_url = "https://api.ipify.org?format=json"
          dns_api_url = "http://edns.ip-api.com/json"

          port_active = utils.is_port_active()
          status_geo_api = utils.test_api(geo_api_url)
          status_ip_api = utils.test_api(ip_api_url)
          status_dns_api = utils.test_api(dns_api_url)

          try:
            if status_geo_api and status_ip_api and status_dns_api:
              if port_active:
                ip = utils.get_public_ip_tor()
                dns = utils.get_dns_tor()
              else:
                ip = utils.get_public_ip()
                dns = utils.get_dns()
              
              response = utils.get_ip_information(ip)

              table = PrettyTable()
              
              table.field_names = ["IP", "Country", "City", "ISP", "Proxy", "DNS"]
              table.add_row(
                [ip['ip'] ,response['country'], response['city'], response['isp'], response['proxy'], dns['dns']['ip']]
              )

              print(table)

          except:
            print("An error occurred, try again later!")
        
        case 3:
          tor_disabled = not utils.is_tor_enabled()

          if tor_disabled:
            print("\nTOR is already disabled!")
          else: 
            try:
              os.system("systemctl stop tor")
              is_disabled = not utils.is_tor_enabled()

              if is_disabled:
                print("\nTOR has been disabled successfully")
              else:
                print("\nTOR is not enabled")
            except:
              print("\nUnable to stop TOR")
        
        case 99:
          os.system("clear")
          print("Program finished!!\n\ngithub.com/rodrigodvalente\n\n")
          break
        
        case _:
          os.system("clear")
          print("\nChoose 1, 2, 3 or 99")

    except:
      print("Choose a valid option!")

if __name__ == "__main__":
  main()