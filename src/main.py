import menu
import utils
import os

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
          pass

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