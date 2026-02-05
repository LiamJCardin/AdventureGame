diff --git a/main.py b/main.py
index 7c0d1a678b59e04273c30d9331ecac5982e84a69..ad3196a1d383f09d7938921473939ea2ee61b222 100644
--- a/main.py
+++ b/main.py
@@ -1,136 +1,139 @@
 # adventure_game_main.py
 
 # import the needed stuff
-from roomclass import room
-from player import player
+from roomclass import createRooms
 
 """
 Description of Game
 -------------------
 This is a text adventure game in which the player uses several commands
 to explore a haunted house full of whacky, weird, and funny creatures.
 
 You came here to recover your Arby's chicken sandwich... but oh no, the door locked behind you!
 Your goals:
   1. FIND YOUR SANDWICH
   2. ESCAPE THE HOUSE
 """
 
+rooms = createRooms()
+currentRoom = rooms[0]
+stopPlaying = False  # game loop control
+
 # Welcome message
 print("Welcome to the Super Awesome Text Adventure Game!")
 print("""
 Your commands are:
   move (north, south, east, west, up, down)
   quit/exit
   drop
   get
   invent (inventory)
   look
   help
 
 Use them to explore the haunted house.
 
 You came here for your Arby’s chicken sandwich, but the door locked behind you!
 Now you must fight for your goals and sanity alike. Good luck, adventurer :)
 
 ===============================================================================================
 """)
-
-# Command Processing System
-stopPlaying = False  # game loop control
+print(currentRoom.getDescription())
 
 
 def getCommand():
     """Get user input and split it into words."""
     return input("Enter command > ").strip().lower().split()
 
 
 def processMove(cmd):
     """Handle movement directions."""
     if len(cmd) != 1:
         print("Invalid move command! Example: move north")
         return
 
     direction = cmd[0]
     match direction:
-        case 'west':
-            print("You move west.")
-        case 'east':
-            print("You move east.")
-        case 'north':
-            print("You move north.")
-        case 'south':
-            print("You move south.")
-        case 'up':
-            print("You climb upward...")
-        case 'down':
-            print("You descend into the darkness below...")
+        case "west" | "east" | "north" | "south" | "up" | "down":
+            new_room_number = currentRoom.getDoor(direction)
+            if new_room_number != currentRoom.number:
+                print(f"You move {direction}.")
+                setCurrentRoom(new_room_number)
+            else:
+                print("You stay where you are.")
         case _:
             print("Invalid direction!")
 
 
 def processGet(cmd):
     print(f"You try to get {' '.join(cmd)} (feature not implemented yet).")
 
 
 def processDrop(cmd):
     print(f"You drop {' '.join(cmd)} (feature not implemented yet).")
 
 
 def processInvent(cmd):
-    print(f"You check your inventory,{' '.join(cmd)}, (feature not implemented yet).")
+    print(f"You check your inventory{' ' + ' '.join(cmd) if cmd else ''} (feature not implemented yet).")
 
 
 def processUse(cmd):
     print(f"You use {' '.join(cmd)} (feature not implemented yet).")
 
-def  processLook(cmd):
-    print(f"the current room you are in {' '.join(cmd)} (large description not yet implimented)")
-    getDescription
+def processLook(cmd):
+    if cmd:
+        print("Just type 'look' to inspect your surroundings.")
+        return
+    print(currentRoom.getDescription())
+
+
+def setCurrentRoom(room_number: int):
+    global currentRoom
+    currentRoom = rooms[room_number - 1]
 
 def processHelp(cmd):
     print("""
 Available commands:
   move <direction> — Move north, south, east, west, up, or down
   get <item>       — Pick up an item
   drop <item>      — Drop an item
   invent           — Check your inventory
   use <item>       — Use an item
   look             — Gets description of room 
   quit             — Quit the game
 """)
 
 
 def processCommand(cmd):
     """Main command dispatcher."""
     global stopPlaying
 
     if not cmd:
         return
 
     match cmd[0]:
         case "quit" | "exit":
             print("You give up and accept your sandwich’s fate. Goodbye!")
             stopPlaying = True
         case "move":
             processMove(cmd[1:])
         case "use":
             processUse(cmd[1:])
         case "get":
             processGet(cmd[1:])
         case "drop":
             processDrop(cmd[1:])
-        case "invent":
+        case "invent" | "inventory":
             processInvent(cmd[1:])
         case "help":
             processHelp(cmd[1:])
-        case "Look" :
+        case "look":
             processLook(cmd[1:])
         case _:
             print("Invalid command! Type 'help' for a list of commands.")
 
 
 # Game Loop
 while not stopPlaying:
     command = getCommand()
-    processCommand(command)
\ No newline at end of file
+    processCommand(command)
