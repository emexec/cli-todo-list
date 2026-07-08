import sys

from user_interface import UserInterface


ui = UserInterface()
try:
    ui.main()
except KeyboardInterrupt:
    print("Bye bye...")
    sys.exit(0)
