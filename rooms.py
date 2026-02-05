diff --git a/roomclass.py b/roomclass.py
index bba984e07c54dd82b41bd6fbf1d428a21429bad1..0762358e2c3cdd93d218be36b11317746ff43e73 100644
--- a/roomclass.py
+++ b/roomclass.py
@@ -1,147 +1,178 @@
-def room():
-    class Room:
-        def __init__( self, number: int,
-                        desc  : str,
-                        ldesc : str,
-                        doors : dict[str,int],
-                        items : list[any] = []):
-            self.number = number
-            self.desc   = desc
-            self.ldesc  = ldesc
-            self.doors  = doors
-            self.items  = items
-            self.firsttime = True
-        
-            def __str__(self):
-                return f"{self.number} : {self.desc} : {self.ldesc}"
-    
-            def getDoor( self, direction ):
-                try:
-                    newRoom = self.doors[direction]
-                except:
-                    print( f'There is no way to move {direction}')
-                    newRoom = self.number
-                return newRoom
-    
-            def getDescription( self ) -> str:
-               if self.firsttime:
-                   self.firsttime = False
-                   return self.ldesc
-               else:
-                   return self.desc
-
-    if __name__ == "__main__":
-          rooms = []
-          room1_short = ""
-          room1_long  = """ As you enter the house you're met with the spooky scary corridor not much in this room, only a
-                        musty desk that looks as if it hasn’t been used for 10 years.
-                        You look around and find a half eaten shoe under the desk you assume the owners must have a
-                        dog.
-                        you have two directions to go east or down """
-          room1_doors = {'down':2,'east':6}
-          room2_short = ""
-          room2_long  = """ As you walk down the stairs to the basement you smell rancid milk. Who could possibly live in a
-                        house with this in the basement!? Once you finally get to the basement you see a bunch of
-                        depowered fridges filled with milk. I guess I know where the smell was coming from.
-                        You look around and find a pair of sentient dentures they start singing so you decide to back
-                        away and leave it to itself.
-                        You have two directions up or east """
-          room2_doors = {'up':1,'east':3}
-          room3_short = ""
-          room3_long  = """The smell of calcium becomes stronger as you walk further into the basement you find a lot
-                        more bottles of rancid milk and as you go on more and more of them are empty. It’s as if
-                        something was drinking the rancid milk........gross.
-                        You look around to find that some of the milk bottles have bites taken out of them. Who's eating
-                        bottles of rancid milk and when can I get out of this god awful basement!?
-                        You have two directions east or west"""
-          room3_doors = {'east':4}
-          room4_short = ""
-          room4_long  = """As you walk into the darkest part of the basement you swiftly move out of the way as a calcium
-                        creature almost stabs you 4 of them one riding a horse stand in the corridor to the next room.
-                        You look around and notice one of the calcium creatures has a knife you might be able to use if
-                        you beat them.
-                        You have two directions east or west"""
-          room4_doors = {'south':5}
-          room5_short = ""
-          room5_long  = """After the long hard battle against the calcium creatures you finally enter the room they were
-                        guarding, the smell of rancid milk is finally gone and inside the room a single table lit by a dim
-                        light on the ceiling. On the table is a big yellow key
-                        You look around and find nothing
-                        Once you pick up the key it turns out it was on a button and right when you realize the door
-                        behind you slams shut you thought that you were down until you realize there's an elevator in
-                        the corner of the room.
-                        You only have one direction to move up."""
-          room5_doors = {'up':1}
-          room6_short = ""
-          room6_long  = """After going east from the spooky scary corridor your met with a room full of spiders. Only
-                        somethings off about these spiders they all only have 1 leg. Their hopping around on One LEG.
-                        I never thought my fear of spiders could get worse until this day.
-                        You look around and find that that tingling on your leg is actually thousands of spider babies
-                        crawling up your leg. You see in the corner that other young spiders are crawling into the eyes
-                        of a dead bird frightened you, bash them off and run for the exit to the room.
-                        You have two directions east or west"""
-          room6_doors = {'west':1,'east':7}
-          room7_short = ""
-          room7_long  = """As you run though the door to escape the 1 legged spiders you don’t even realize the door
-                        locked behind you as you brush off and crush the rest of the spiders you start hearing music
-                        come one it’s maria karry and she’s singing all I want for christmas is you.the doors seal but you do use your
-                        knife to pry them oppen
-                        your direcions are either west or south"""
-          room7_doors = {'west':6,'south':8}
-          room8_short = ""
-          room8_long  = """Once you got out of that hell  you scrambled to the next room believing there could be nothing worse then what you just suffered.Looking ahead you see absolutely nothing other than a door with a simple lock……oh the room is ever so slightly flooded and i’m not wearing shoes only socks why?
-                        You look around…theres nothing to look at.
-                        You can move West or north if you want to go back there.
-                        """
-          room8_doors = {'north':7,'west':9}
-          room9_short = ""
-          room9_long  = """This room looked normal at first until you felt the sand.and realized the entire room was made of sand.This sand was of course wet and full of sharp sticks
-                        and fake human skulls(or real I can’t really tell).There is also a lot of worms. Wormmy Worrmmy worms to be exact.(they have legs)
-                        specifically one leg because of course they would OF COUR------it’s fine.(one legged spider ptsd)"""
-          room9_doors = {'west':10,'east':9}
-          room10_short = ""
-          room10_long  = """After getting out of that gross room you hear faint clown music in the distance.This would be
-                        of worry to you if not for the fact that you’ve suffered enough to care.This room is full of  mirrors 
-                        You run head first into the mirrors many times trying to find your way around the room. You have gained a headache.
-                         """
-          room10_doors = {'south':11,'east':9}
-          room11_short = ""
-          room11_long  = """Yet again the circus music becomes more clear as you get further into the house but you think nothing
-                        of it after all what could you go though that you haven't already? Oh joy this room seems to be filled with jets firing out heated
-                        pressurized slime While walking this slime pelts and singes your skin so you run for the exist trying to get out of there.
-                        """
-          room11_doors = {'north':10,'south':12}
-          room12_short = ""
-          room12_long  = ""
-          room12_doors = {'north':11,'east':13}
-          room13_short = ""
-          room13_long  = ""
-          room13_doors = {"east":14,'west':13}
-          room14_short = ""
-          room14_long  = ""
-          room14_doors = {'north':15,'west':13}
-          room15_short = ""
-          room15_long  = ""
-          room15_doors = {'north':16,'south':15}
-          room16_short = ""
-          room16_long =""
-          room16_doors = {}
-          rooms.append( Room( 1, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 2, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 3, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 4, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 5, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 6, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 7, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 8, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 9, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 10, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 11, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 12, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 13, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 14, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 15, room1_short, room1_long, room1_doors, None ) )
-          rooms.append( Room( 16, room1_short, room1_long, room1_doors, None ) )
-    
-    for room in rooms:
-           print( room )
\ No newline at end of file
+class Room:
+    def __init__(self, number: int, desc: str, ldesc: str, doors: dict[str, int], items=None):
+        if items is None:
+            items = []
+        self.number = number
+        self.desc = desc
+        self.ldesc = ldesc
+        self.doors = doors
+        self.items = items
+        self.firsttime = True
+
+    def __str__(self):
+        return f"{self.number}: {self.desc}"
+
+    def getDoor(self, direction):
+        if direction in self.doors:
+            return self.doors[direction]
+        print(f"There is no way to move {direction}.")
+        return self.number
+
+    def getDescription(self) -> str:
+        if self.firsttime:
+            self.firsttime = False
+            return self.ldesc
+        return self.desc
+
+
+def createRooms():
+    rooms = []
+
+    room1_short = ""
+    room1_long = (
+        "As you enter the house you're met with the spooky scary corridor not much in this room, only a\n"
+        "musty desk that looks as if it hasn’t been used for 10 years.\n"
+        "You look around and find a half eaten shoe under the desk you assume the owners must have a\n"
+        "dog.\n"
+        "you have two directions to go east or down"
+    )
+    room1_doors = {"down": 2, "east": 6}
+
+    room2_short = ""
+    room2_long = (
+        "As you walk down the stairs to the basement you smell rancid milk. Who could possibly live in a\n"
+        "house with this in the basement!? Once you finally get to the basement you see a bunch of\n"
+        "depowered fridges filled with milk. I guess I know where the smell was coming from.\n"
+        "You look around and find a pair of sentient dentures they start singing so you decide to back\n"
+        "away and leave it to itself.\n"
+        "You have two directions up or east"
+    )
+    room2_doors = {"up": 1, "east": 3}
+
+    room3_short = ""
+    room3_long = (
+        "The smell of calcium becomes stronger as you walk further into the basement you find a lot\n"
+        "more bottles of rancid milk and as you go on more and more of them are empty. It’s as if\n"
+        "something was drinking the rancid milk........gross.\n"
+        "You look around to find that some of the milk bottles have bites taken out of them. Who's eating\n"
+        "bottles of rancid milk and when can I get out of this god awful basement!?\n"
+        "You have two directions east or west"
+    )
+    room3_doors = {"east": 4}
+
+    room4_short = ""
+    room4_long = (
+        "As you walk into the darkest part of the basement you swiftly move out of the way as a calcium\n"
+        "creature almost stabs you 4 of them one riding a horse stand in the corridor to the next room.\n"
+        "You look around and notice one of the calcium creatures has a knife you might be able to use if\n"
+        "you beat them.\n"
+        "You have two directions east or west"
+    )
+    room4_doors = {"south": 5}
+
+    room5_short = ""
+    room5_long = (
+        "After the long hard battle against the calcium creatures you finally enter the room they were\n"
+        "guarding, the smell of rancid milk is finally gone and inside the room a single table lit by a dim\n"
+        "light on the ceiling. On the table is a big yellow key\n"
+        "You look around and find nothing\n"
+        "Once you pick up the key it turns out it was on a button and right when you realize the door\n"
+        "behind you slams shut you thought that you were down until you realize there's an elevator in\n"
+        "the corner of the room.\n"
+        "You only have one direction to move up."
+    )
+    room5_doors = {"up": 1}
+
+    room6_short = ""
+    room6_long = (
+        "After going east from the spooky scary corridor your met with a room full of spiders. Only\n"
+        "somethings off about these spiders they all only have 1 leg. Their hopping around on One LEG.\n"
+        "I never thought my fear of spiders could get worse until this day.\n"
+        "You look around and find that that tingling on your leg is actually thousands of spider babies\n"
+        "crawling up your leg. You see in the corner that other young spiders are crawling into the eyes\n"
+        "of a dead bird frightened you, bash them off and run for the exit to the room.\n"
+        "You have two directions east or west"
+    )
+    room6_doors = {"west": 1, "east": 7}
+
+    room7_short = ""
+    room7_long = (
+        "As you run though the door to escape the 1 legged spiders you don’t even realize the door\n"
+        "locked behind you as you brush off and crush the rest of the spiders you start hearing music\n"
+        "come one it’s maria karry and she’s singing all I want for christmas is you.the doors seal but you do use your\n"
+        "knife to pry them oppen\n"
+        "your direcions are either west or south"
+    )
+    room7_doors = {"west": 6, "south": 8}
+
+    room8_short = ""
+    room8_long = (
+        "Once you got out of that hell  you scrambled to the next room believing there could be nothing worse then what you just suffered."
+        "Looking ahead you see absolutely nothing other than a door with a simple lock……oh the room is ever so slightly flooded and i’m not wearing shoes only socks why?\n"
+        "You look around…theres nothing to look at.\n"
+        "You can move West or north if you want to go back there."
+    )
+    room8_doors = {"north": 7, "west": 9}
+
+    room9_short = ""
+    room9_long = (
+        "This room looked normal at first until you felt the sand.and realized the entire room was made of sand.This sand was of course wet and full of sharp sticks\n"
+        "and fake human skulls(or real I can’t really tell).There is also a lot of worms. Wormmy Worrmmy worms to be exact.(they have legs)\n"
+        "specifically one leg because of course they would OF COUR------it’s fine.(one legged spider ptsd)"
+    )
+    room9_doors = {"west": 10, "east": 9}
+
+    room10_short = ""
+    room10_long = (
+        "After getting out of that gross room you hear faint clown music in the distance.This would be\n"
+        "of worry to you if not for the fact that you’ve suffered enough to care.This room is full of  mirrors \n"
+        "You run head first into the mirrors many times trying to find your way around the room. You have gained a headache."
+    )
+    room10_doors = {"south": 11, "east": 9}
+
+    room11_short = ""
+    room11_long = (
+        "Yet again the circus music becomes more clear as you get further into the house but you think nothing\n"
+        "of it after all what could you go though that you haven't already? Oh joy this room seems to be filled with jets firing out heated\n"
+        "pressurized slime While walking this slime pelts and singes your skin so you run for the exist trying to get out of there."
+    )
+    room11_doors = {"north": 10, "south": 12}
+
+    room12_short = ""
+    room12_long = ""
+    room12_doors = {"north": 11, "east": 13}
+
+    room13_short = ""
+    room13_long = ""
+    room13_doors = {"east": 14, "west": 13}
+
+    room14_short = ""
+    room14_long = ""
+    room14_doors = {"north": 15, "west": 13}
+
+    room15_short = ""
+    room15_long = ""
+    room15_doors = {"north": 16, "south": 15}
+
+    room16_short = ""
+    room16_long = ""
+    room16_doors = {}
+
+    rooms.append(Room(1, room1_short, room1_long, room1_doors))
+    rooms.append(Room(2, room2_short, room2_long, room2_doors))
+    rooms.append(Room(3, room3_short, room3_long, room3_doors))
+    rooms.append(Room(4, room4_short, room4_long, room4_doors))
+    rooms.append(Room(5, room5_short, room5_long, room5_doors))
+    rooms.append(Room(6, room6_short, room6_long, room6_doors))
+    rooms.append(Room(7, room7_short, room7_long, room7_doors))
+    rooms.append(Room(8, room8_short, room8_long, room8_doors))
+    rooms.append(Room(9, room9_short, room9_long, room9_doors))
+    rooms.append(Room(10, room10_short, room10_long, room10_doors))
+    rooms.append(Room(11, room11_short, room11_long, room11_doors))
+    rooms.append(Room(12, room12_short, room12_long, room12_doors))
+    rooms.append(Room(13, room13_short, room13_long, room13_doors))
+    rooms.append(Room(14, room14_short, room14_long, room14_doors))
+    rooms.append(Room(15, room15_short, room15_long, room15_doors))
+    rooms.append(Room(16, room16_short, room16_long, room16_doors))
+
+    return rooms
