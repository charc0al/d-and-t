#created 10/19/09  -JL

#notes:
#use this to run in order to get reset functionality. There are weird graphical glitches after a reset, though, apparently from uncleared variables.

import gtest, pygame

"""
window=pygame.display.set_mode((640, 480), 0, 32)
pygame.display.set_caption("Death and Taxes")#"Stick Warrior")
screen=pygame.display.get_surface()

file = open('story.txt', 'r')

story = file.read()
"""

while True:
  g=gtest.Game()
  g.run()
  pygame.quit()
  #print "RESTART!!!!!!!!!!!!!!!!!!!!!!!!11111111111111111!!!!!!!!!!!!!!!!!!!!!"
  del g
  #g=None
  #mess with memory, delay the program
  #temp=[]
  #for i in range(1000):
  #  for j in range(1000):
  #    for k in range(1000):
  #      for l in range(1000):
  #        temp.append((i, j, k, l))
  #del temp
