from menu import menu_art
import os

def main():
  while True:
    print(menu_art)
    
    try:
      menu_option = int(input("\nChoose an option:"))
      
      match menu_option:
        case 1:
          pass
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