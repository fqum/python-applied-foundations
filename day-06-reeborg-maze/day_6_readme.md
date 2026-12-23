Day 6 - Reeborg's World

This code is for Reeborg's World in the browser, not a normal local Python file, because it uses functions like move(), turn_left(), right_is_clear(), and at_goal().

Files

hurdle_1.py to hurdle_4.py are my tries for the hurdles.
maze.py is my maze code.

Notes from trying the maze

I added a small setup before the loop so the robot moves forward while front_is_clear() and then turns left, because I kept hitting a loop in one spot.

One thing I still need to check is what happens if a map goes straight to the goal during that first loop, since I did not check at_goal() there.

It worked on my runs, though I want to test more maps later to be sure the loop is really gone.