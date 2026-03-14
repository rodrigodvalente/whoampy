import menu
import utils
import os

def main():
  while True:
    print(menu.menu_art)
    
    try:
      menu_option = int(input("\nChoose an option:"))
      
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
                print("TOR has been enabled successfully")
              else:
                print("TOR is not enabled")

            except:
              print("\nUnable to start TOR")

        case 2:
          pass
        case 3:
          pass
        case 99:
          break
        case _:
          os.system("clear")
          print("\nChoose 1, 2, 3 or 99")

    except:
      print("Choose a valid option!")

if __name__ == "__main__":
  main()

