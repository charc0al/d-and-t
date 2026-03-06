#created 9/32/09  -JL
#modified 10/14/09  -JL  added offset rendering to render- (needs work?)
#modified 10/17/09  -JL  added collision processing routine.
#modified 10/19/09  -JL
#merged code from CM 10/20/09  -JL, aka Dr. Frankenstein
#modified 10/20/09  -JL
#modified 10/26/09  -JL
#modified 10/28/09  -JL
#modified 10/29/09  -JL
#modified 10/30/09  -JL



#notes:

######





import pygame, sys, os, threading, sound, random
from pygame.locals import *

def input(events, keystate):
  for event in events:
    if event.type == KEYDOWN:
      #print event
      keystate.append(event.key)
    elif event.type== KEYUP:
      #print event
      try:
        keystate.remove(event.key)
      except ValueError:
        print("Keyup without keydown!")
        
    elif event.type == QUIT:
      #print event
      sys.exit(0)
    else:
      print(event)

def render(screen, dirty_rects, dirty, mainmap, sprites, hud, flip=True):
  #dirty_rects is the list of rects to redraw the map on
  #dirty is the list of sprites to redraw
  #print len(sprites)
  #print len(dirty_rects)
  #print len(dirty)
  if mainmap.camera(screen)==True:
    mainmap.camera(screen)
    while dirty_rects!=[]:
      dirty_rects.pop()
    while dirty!=[]:
      dirty.pop()
    screen.blit(mainmap.background, (0,0))
    for sprt in sprites:
      sprt.update(screen, mainmap.getoff())
    mainmap.draw(screen)

    #hud
    tx=screen.get_rect().w-(hud[0].get_rect().w+10)
    screen.blit(hud[0], (tx, 10))
    h=mainmap.player.health
    if h>0:
      s=pygame.Surface((h, 10), 0, screen)
      o=int(2.55*h)
      s.fill((255-o,o,0))#add color change later?
      screen.blit(s, (tx+10, 20))

    if flip:
      pygame.display.flip()
    mainmap.redrawn()

  else:
    if dirty_rects!=[]:
      if mainmap.background!=None:
        #print "here!"
        for rect in dirty_rects:
          #scrolling background- use something other than temp.topleft
          #print rect
          #print sprites
          temp2=Rect(rect.left-mainmap.getoff()[0], rect.top-mainmap.getoff()[1], rect.w, rect.h)
          screen.blit(mainmap.background, temp2.topleft, temp2)
        while dirty_rects!=[]:
          dirty_rects.pop()
      else:
        pass #add color fill later

      mainmap.draw(screen)

      for i in range(len(dirty)):
        dirty.pop().update(screen, mainmap.getoff())



    tx=screen.get_rect().w-(hud[0].get_rect().w+10)
    screen.blit(hud[0], (tx, 10))
    h=mainmap.player.health
    if h>0:
      s=pygame.Surface((h, 10), 0, screen)
      o=int(2.55*h)
      s.fill((255-o,o,0))#add color change later?
      screen.blit(s, (tx+10, 20))



    if flip:
      pygame.display.flip()
  flip=True#fallback

def physics(character, tempenemies, mainmap, sprites, projectiles, powerups, sounds, over):
  #if mainmap.collide(character):
  #  print "Collision with map!"

  p_e=compare_collide( [character], tempenemies)
  p_pu=compare_collide( [character], powerups)
  shot_e=compare_collide( projectiles, tempenemies)

  col=p_e+p_pu+shot_e

  #col = collisions(sprites, [])#needs explicit parameter to avoid a Python bug...
  #print "sprites:"
  #print sprites
  #print "col:"

  #print powerups, [p.type for p in powerups]
  """if powerups!=[]:
    if ((powerups[0], character) in p_pu) or ((character, powerups[0]) in p_pu):"""
  for p in p_pu:
    if p[1].type=="Coin":
      sounds[0].play()
      powerups[0].kill(over)#, sprites, powerups)
      character.health = 100
      #mainmap.background.blit(pygame.font.Font(None, 22).render("Coin of Power collected; the world is safe... for now.", True, pygame.Color(0,0,0)), (0,0))#hack
    #print over.labels, over.core

    elif p[1].type=="Pirateexit":
      mainmap.hackloader="pirate.map"
      #sound.bg_change(background_music[3])
      #sounds[6].play()
    elif p[1].type=="Ninjaexit":
      mainmap.hackloader="ninja.map"
      #sound.bg_change(background_music[0])
    elif p[1].type=="Robotexit":
      mainmap.hackloader="robot.map"
      #sound.bg_change(background_music[0])
    elif p[1].type=="DCexit":
      mainmap.hackloader="dc.map"
      #sound.bg_change(background_music[1])
      #sounds[4].play()
    elif p[1].type=="Endexit":
      mainmap.hackloader="Done"
 
  for c in p_e:
    if character in c:
      character.health-=1#sounds[3].play()#test
      #print character.health

  sblacklist=[]
  eblacklist=[]
  for c in shot_e:
    if (c[0] not in sblacklist) and (c[1] not in eblacklist):
      sblacklist.append(c[0])
      eblacklist.append(c[1])
      c[0].kill(over)
      c[1].kill(over)
    
    mainmap.redraw=True #HACK
    

  #########################################################



  """if col!=[]:
    playercols=[c for c in col if character in c]
    if powerups!=[]:
      if ((powerups[0], character) in col) or ((character, powerups[0]) in col):
        sounds[0].play()
        powerups[0].kill(over)#, sprites, powerups)
        mainmap.background.blit(pygame.font.Font(None, 22).render("Coin of Power collected; the world is safe... for now.", True, pygame.Color(0,0,0)), (0,0))#hack
        
    for e in tempenemies:
      if [c for c in playercols if e in c]!=[]:
        sounds[3].play()#test"""
      
    #print col
  #printer=multiprinter(str(col))
  #printer.start()
  #if col!=[]:
  #  print col[0][0].posn(), " ", col[0][1].posn()

  gravity=1
  character.velocity[1] = character.velocity[1] + gravity
  #print character.velocity
  if abs(character.velocity[0])>60:
    if character.velocity[0]>60:
      character.velocity[0]=60
    else:
      character.velocity[0]=-60

  if abs(character.velocity[1])>60:
    if character.velocity[1]>60:
      character.velocity[1]=60
      character.onGround=0
    else:
      character.velocity[1]=-60
      character.onGround=0

  character.move(tadd(character.posn(), character.velocity))
  if character.getdirect()==1:
    temp=1
  else:
    temp=-1

 # print "bottom-right ", tadd(character.dim(), character.posn()), " ", character.velocity
  if character.velocity[1]>=0:
    v1=0
    v2=-character.velocity[1]
  else:
    v1=-character.velocity[1]
    v2=0
  if mainmap.adv_collide(character, 3+character.getdirect(), v1, v2):#character.velocity[1])):
    #print "h map collide!"
    if character.getdirect()==0:
      character.move((character.posn()[0]+(mainmap.tilesize[0]-((character.posn()[0]-1)%mainmap.tilesize[0])),character.posn()[1]))
    else:
      character.move((character.posn()[0]+mainmap.tilesize[0]-character.dim()[0]-(character.posn()[0]%mainmap.tilesize[0]), character.posn()[1]))#hack

  if mainmap.adv_collide(character, 2, 0, -character.velocity[0]):#guessed offsets- finetune later
    #print "Mapcollide!"
    character.velocity[1]=0
    #if not character.onGround==1:
    character.move((character.posn()[0],character.posn()[1]-(character.posn()[1] % mainmap.tilesize[1])+(mainmap.tilesize[1]-character.dim()[1])))
    character.onGround=1
  elif mainmap.adv_collide(character, 1, -character.velocity[0], 0):
    character.velocity[1]=0
    character.move((character.posn()[0], character.posn()[1]+(mainmap.tilesize[1]-(character.posn()[1]%mainmap.tilesize[1]))))

   #if mainmap.adv_collide(character, 3+character.getdirect(), 0, -10):
   #   if character.getdirect()==0:
   #     character.move((character.posn()[0]+(mainmap.tilesize[0]-((character.posn()[0]-1)%mainmap.tilesize[0])),character.posn()[1]))
   #   else:
   #     character.move((character.posn()[0]-(character.posn()[0]%character.dim()[0]), character.posn()[1]))#hack

    #projectile_physics(projectiles, character, mainmap, sprites)


  projectile_physics(projectiles, character, mainmap, sprites, over)






  

#will expand; add regular physics handlers later
def projectile_physics(projlist, character, mainmap, sprites, over):
  for proj in projlist:
    #proj.test()
    proj.move((proj.posn()[0]+proj.vel[0], proj.posn()[1]+proj.vel[1]))
    if proj.ranger(abs(proj.vel[0])+abs(proj.vel[1])):
      #replace range update later if needed
      proj.kill(over)#killsprite(proj, sprites, projlist)
      continue
    #replace with collide() later
    if proj.vel[0] >= 0:
      d=4
    else:
      d=3
    if mainmap.adv_collide(proj, d):
      mainmap.redraw=True      
      proj.kill(over)#killsprite(proj, sprites, projlist)
      continue
    proj.vel=(proj.vel[0]-proj.drag[0], proj.vel[1]-proj.drag[1])

def killsprite(proj, sprites, others=None):
      proj.move((-1000, -1000))
      sprites.remove(proj)
      if others!=None:
        others.remove(proj)

#returns all pairs of colliding objects in a given list; keep input SHORT
#  suggestion: divide objects into relevant collision catagories, and feed them
#    in in pieces. rlist=[] as a parameter doesn't work correctly...
def collisions(collist, rlist):
  #print "rlist"
  #print rlist
  if len(collist)>1:
    templist=collist[:]#copy collist- find better method if memory issues arise 
    test=templist.pop()
    for temp in test.testcollide(templist):
      rlist.append((test, temp))
    return collisions(templist, rlist)
  else:
    return rlist

def compare_collide(list1, list2):
  rlist=[]
  for spr in list1:
    temp=spr.testcollide(list2)
    for s in temp:
      if s.type != "Dead":
        rlist.append((spr, s))
  return rlist

def AI(character, tempenemies, mainmap, over, anim_timer = 0, anim_delay = 10):
  for i in range(len(tempenemies)):
    if (abs(character.pos[0] - tempenemies[i].pos[0]) <= mainmap.tilesize[0]*10) & (abs(character.pos[1] - tempenemies[i].pos[1]) <= mainmap.tilesize[1]*10):
      x, y=tempenemies[i].pos
      if tempenemies[i].type == "Dead":
        if tempenemies[i].velocity < mainmap.tilesize[1]:
          tempenemies[i].velocity+=1
        y+=tempenemies[i].velocity
        #if tempenemies[i].pos[1] - tempenemies[i].spawnpos[1] > 2*mainmap.tilesize[1]:
        #  tempenemies[i].type = "Erased"
      if tempenemies[i].type == "Erased":
        x = 0
        y = 0
      if tempenemies[i].type == "Robot1":#changed
        if tempenemies[i].active >= 6:
          tempenemies[i].dirt()
          tempenemies[i].active = 0
        elif anim_timer%anim_delay == 0:
          tempenemies[i].dirt()
          tempenemies[i].active = tempenemies[i].active + 1

        if abs(tempenemies[i].spawnpos[0] - tempenemies[i].pos[0]) >= mainmap.tilesize[0]*3:
          if tempenemies[i].direction == 1:
            tempenemies[i].direction = 0
          else:
            tempenemies[i].direction = 1
        #elif (tempenemies[i].direction == 1) & ((mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0) or (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0] + 1][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] == 0)):
        elif (tempenemies[i].direction == 1) & ((mainmap.core[int(tempenemies[i].pos[0]/mainmap.tilesize[0])+1][int(tempenemies[i].pos[1]/mainmap.tilesize[1])] != 0) or (mainmap.core[int(tempenemies[i].pos[0]/mainmap.tilesize[0])+1][int(tempenemies[i].pos[1]/mainmap.tilesize[1])+1] == 0)):
          if tempenemies[i].direction == 1:
            tempenemies[i].direction = 0
          else:
            tempenemies[i].direction = 1
        elif (tempenemies[i].direction == 0) & ((mainmap.core[int(tempenemies[i].pos[0]/mainmap.tilesize[0])-0][int(tempenemies[i].pos[1]/mainmap.tilesize[1]) + 0] != 0) or (mainmap.core[int(tempenemies[i].pos[0]/mainmap.tilesize[0] - 0)][int(tempenemies[i].pos[1]/mainmap.tilesize[1])+1] == 0)):
          if tempenemies[i].direction == 1:
            tempenemies[i].direction = 0
          else:
            tempenemies[i].direction = 1
        if tempenemies[i].direction == 1:
          x+=1
        else:
          x-=1
         
  
      if tempenemies[i].type == "Pirate1":#changed
        tempenemies[i].active=1
        if tempenemies[i].active >=2:
          tempenemies[i].dirt()
          tempenemies[i].active = 1
        elif anim_timer%anim_delay == 0:
          tempenemies[i].dirt()
          tempenemies[i].active = 0
        if (character.pos[1]/mainmap.tilesize[0] == tempenemies[i].pos[1]/mainmap.tilesize[0]) & character.onGround:
          tempenemies[i].spawnpos = tempenemies[i].pos
          if abs(character.pos[0] - tempenemies[i].pos[0]) <= mainmap.tilesize[0]*3:
            if (character.pos[0] > tempenemies[i].pos[0]+4) & (mainmap.core[(tempenemies[i].pos[0]-40)/mainmap.tilesize[0] + 1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 1] != 0) & (mainmap.core[(tempenemies[i].pos[0]-35)/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] == 0):
              x+=4
              tempenemies[i].direction = 1
              tempenemies[i].dirt()
              tempenemies[i].active = 2
            elif (character.pos[0] < tempenemies[i].pos[0]-4) & (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0] - 0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 1] != 0) & (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] == 0):
              x-=4
              tempenemies[i].direction = 0
              tempenemies[i].dirt()
              tempenemies[i].active = 2
            else:
              tempenemies[i].dirt()
              tempenemies[i].active = 0

          else:
            tempenemies[i].dirt()
            tempenemies[i].active = 0
            random.seed()
            if (abs(tempenemies[i].spawnpos[0] - tempenemies[i].pos[0]) >= mainmap.tilesize[0]*3) or (random.randrange(0,100) == random.randrange(0,100)):
              if tempenemies[i].direction == 1:
                tempenemies[i].direction = 0
              else:
                tempenemies[i].direction = 1
            elif (tempenemies[i].direction == 1) & ((mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0) or (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0] + 1][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] == 0)):
              if tempenemies[i].direction == 1:
                tempenemies[i].direction = 0
              else:
                tempenemies[i].direction = 1
            elif (tempenemies[i].direction == 0) & ((mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0) or (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0] - 0][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] == 0)):
              if tempenemies[i].direction == 1:
                tempenemies[i].direction = 0
              else:
                tempenemies[i].direction = 1
            if tempenemies[i].direction == 1:
              x+=2
            else:
              x-=2
        else: #I realize this block is exactly the same as the one above, but it was last minute and I couldn't find a better way to do it.
          tempenemies[i].dirt()
          tempenemies[i].active = 0
          random.seed()
          if (abs(tempenemies[i].spawnpos[0] - tempenemies[i].pos[0]) >= mainmap.tilesize[0]*3) or (random.randrange(0,100) == random.randrange(0,100)):
            if tempenemies[i].direction == 1:
              tempenemies[i].direction = 0
            else:
              tempenemies[i].direction = 1
          elif (tempenemies[i].direction == 1) & ((mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0) or (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0] + 1][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] == 0)):
            if tempenemies[i].direction == 1:
              tempenemies[i].direction = 0
            else:
              tempenemies[i].direction = 1
          elif (tempenemies[i].direction == 0) & ((mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0) or (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0] - 0][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] == 0)):
            if tempenemies[i].direction == 1:
              tempenemies[i].direction = 0
            else:
              tempenemies[i].direction = 1
          if tempenemies[i].direction == 1:
            x+=2
          else:
            x-=2
          
      if tempenemies[i].type == "Ninja1":#changed
        tempenemies[i].dirt()
        tempenemies[i].active=1
        tempenemies[i].onGround=0
        if tempenemies[i].active >=2:
          tempenemies[i].dirt()
          tempenemies[i].active = 1
        elif anim_timer%anim_delay == 0:
          tempenemies[i].dirt()
          tempenemies[i].active = 1
        random.seed()
        if (abs(tempenemies[i].spawnpos[0] - tempenemies[i].pos[0]) >= mainmap.tilesize[0]*3) or (random.randrange(0,100) == random.randrange(0,100)):
          if tempenemies[i].direction == 1:
            tempenemies[i].direction = 0
          else:
            tempenemies[i].direction = 1
        elif (tempenemies[i].direction == 1) & (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0):
          tempenemies[i].direction = 0
        elif (tempenemies[i].direction == 0) & (mainmap.core[(tempenemies[i].pos[0]+15)/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0):
          tempenemies[i].direction = 1
        if tempenemies[i].direction == 1:
          random.seed()
          x+=4
        else:
          random.seed()
          x-=4
        
        if (tempenemies[i].velocity <= 0) & (mainmap.core[(tempenemies[i].pos[0]+20)/mainmap.tilesize[0]][tempenemies[i].pos[1]/mainmap.tilesize[1]-0] != 0):
          tempenemies[i].velocity = 0
        if mainmap.core[(tempenemies[i].pos[0]+20)/mainmap.tilesize[0]][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] != 0:
          tempenemies[i].onGround=1
          tempenemies[i].velocity=0
          y -= tempenemies[i].pos[1]%mainmap.tilesize[1]
  
        if tempenemies[i].onGround:
          random.seed()
          tempenemies[i].dirt()
          tempenemies[i].active = 0
          #random.randrange(0,100)
          if random.randrange(0,20) == random.randrange(0,20):
            random.seed()
            tempenemies[i].velocity = random.randrange(-18,-15) #short jump
            tempenemies[i].onGround = 0
        else:
          tempenemies[i].velocity += 1
        
        y+= tempenemies[i].velocity
        
          
      if tempenemies[i].type == "Agent1":#changed
        if (tempenemies[i].velocity <= 0) & ((mainmap.core[(tempenemies[i].pos[0]+20)/mainmap.tilesize[0]][tempenemies[i].pos[1]/mainmap.tilesize[1]-0] != 0) or (tempenemies[i].pos[1]/mainmap.tilesize[1] < 1)):
          tempenemies[i].velocity = 0
        if ((abs(character.pos[0] - tempenemies[i].pos[0]) >= mainmap.tilesize[0]*5) or (abs(character.pos[1] - tempenemies[i].pos[1]) >= mainmap.tilesize[0]*3)) or (abs(tempenemies[i].pos[1] - character.pos[1]) >= mainmap.tilesize[0]*1) & (abs((character.pos[0]-0) - tempenemies[i].pos[0]) <= abs(tempenemies[i].pos[1] - character.pos[1])-40): #outside enemy "field of vision"
          if tempenemies[i].active >=6:
            tempenemies[i].dirt()
            tempenemies[i].active = 1
          elif anim_timer%10 == 0:
            if tempenemies[i].onGround:
              tempenemies[i].dirt()
              tempenemies[i].active = tempenemies[i].active+1
		  
          if mainmap.core[(tempenemies[i].pos[0]+20)/mainmap.tilesize[0]][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] != 0:
            tempenemies[i].onGround=1
            tempenemies[i].velocity=0
            y -= tempenemies[i].pos[1]%mainmap.tilesize[1]	
          else:
            tempenemies[i].onGround = 0		  
          if tempenemies[i].onGround==0:
            tempenemies[i].velocity += 1
          random.seed()  
          if ((tempenemies[i].spawnpos[0] - tempenemies[i].pos[0]) >= mainmap.tilesize[0]*3) or (random.randrange(0,150) == random.randrange(0,150)):
            tempenemies[i].spawnpos = tempenemies[i].pos
            if tempenemies[i].onGround:
              tempenemies[i].direction = 1
          elif ((tempenemies[i].pos[0] - tempenemies[i].spawnpos[0]) >= mainmap.tilesize[0]*3) or (random.randrange(0,150) == random.randrange(0,150)):
            tempenemies[i].spawnpos = tempenemies[i].pos
            if tempenemies[i].onGround:
              tempenemies[i].direction = 0
            
			
          elif (tempenemies[i].onGround) & (tempenemies[i].direction == 1) & ((mainmap.core[(tempenemies[i].pos[0]-30)/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0) or (mainmap.core[(tempenemies[i].pos[0]-20)/mainmap.tilesize[0] + 1][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] == 0)):
            if tempenemies[i].direction == 1:
              tempenemies[i].direction = 0
            else:
              tempenemies[i].direction = 1
          elif (tempenemies[i].onGround) & (tempenemies[i].direction == 0) & ((mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] != 0) or (mainmap.core[tempenemies[i].pos[0]/mainmap.tilesize[0] - 0][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] == 0)):
            if tempenemies[i].direction == 1:
              tempenemies[i].direction = 0
            else:
              tempenemies[i].direction = 1

          if tempenemies[i].direction == 1:
            x+=2
          else:
            x-=2
		
        elif (abs((tempenemies[i].pos[0]+30) - (character.pos[0]+18)) <= 20) & (abs(character.pos[1] - tempenemies[i].pos[1]) < 5) & tempenemies[i].onGround:
          if (tempenemies[i].active != 7) and (tempenemies[i].active != 0):
            tempenemies[i].dirt()
            tempenemies[i].active=7
          elif anim_timer%7 == 0:
            if tempenemies[i].active == 7:
              tempenemies[i].dirt()
              if tempenemies[i].direction==0:
                x+=10
              else:
                x+=0
              tempenemies[i].active = 0
            else:
              tempenemies[i].dirt()
              if tempenemies[i].direction==0:
                x-=10
              else:
                x+=0
              tempenemies[i].active = 7
		
		  
        else: #if the agent can "see" the player
          if tempenemies[i].active >=6:
            tempenemies[i].dirt()
            tempenemies[i].active = 1
          elif anim_timer%5 == 0:
            if tempenemies[i].onGround:
              tempenemies[i].dirt()
              tempenemies[i].active = tempenemies[i].active+1
			
          if mainmap.core[(tempenemies[i].pos[0]+20)/mainmap.tilesize[0]][tempenemies[i].pos[1]/mainmap.tilesize[1]+1] != 0:
            tempenemies[i].onGround=1
            tempenemies[i].velocity=0
            y -= tempenemies[i].pos[1]%mainmap.tilesize[1]	
          else:
            tempenemies[i].onGround = 0
          if tempenemies[i].onGround==0:
            if ((tempenemies[i].pos[1] < (mainmap.dim[1] - mainmap.tilesize[1])) & tempenemies[i].velocity < 60):
              tempenemies[i].velocity += 1	
            if tempenemies[i].velocity < 0:
              tempenemies[i].dirt()
              tempenemies[i].active = 9
            else:
              tempenemies[i].dirt()			
              tempenemies[i].active = 8			
          if (character.pos[0] > tempenemies[i].pos[0]+4):
            if tempenemies[i].onGround:
              tempenemies[i].direction = 1
            if (mainmap.core[(tempenemies[i].pos[0]-20)/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] == 0): #path is clear in front of the agent
              if tempenemies[i].onGround==1:
                x+=3
              elif (mainmap.core[(tempenemies[i].pos[0]+10)/mainmap.tilesize[0]+1][(tempenemies[i].pos[1]+40)/mainmap.tilesize[1] + 0] == 0): #if nothing is in the way
                x+=3
            
            elif (mainmap.core[(tempenemies[i].pos[0]-20)/mainmap.tilesize[0]+1][(tempenemies[i].pos[1]-30)/mainmap.tilesize[1] + 0] == 0):#if there is only 1 block in the way with an empty space above it
              tempenemies[i].velocity = -13
            else:
              tempenemies[i].dirt()
              tempenemies[i].active = 0
			#DO NOT CHANGE THESE
            if tempenemies[i].onGround & (tempenemies[i].pos[1] < (mainmap.dim[1]*mainmap.tilesize[1] - mainmap.tilesize[1]*2)):
              if (mainmap.core[(tempenemies[i].pos[0]-20)/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] == 0) & (mainmap.core[(tempenemies[i].pos[0]-20)/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 1] == 0) & (mainmap.core[(tempenemies[i].pos[0]-20)/mainmap.tilesize[0]+1][tempenemies[i].pos[1]/mainmap.tilesize[1] + 2] == 0):
                if (mainmap.core[(tempenemies[i].pos[0]+20)/mainmap.tilesize[0]][tempenemies[i].pos[1]/mainmap.tilesize[1]-1] == 0):
                  if abs(character.pos[1] - tempenemies[i].pos[1]) < 2*mainmap.tilesize[1]:
                    tempenemies[i].velocity = -17
                    tempenemies[i].spawnpos = tempenemies[i].pos
            
          elif (character.pos[0] < tempenemies[i].pos[0]-4):
            if tempenemies[i].onGround:
              tempenemies[i].direction = 0
            if (mainmap.core[(tempenemies[i].pos[0]+10)/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] == 0):
              if tempenemies[i].onGround==1:
                x-=3
              elif (mainmap.core[(tempenemies[i].pos[0]+10)/mainmap.tilesize[0]-0][(tempenemies[i].pos[1]+40)/mainmap.tilesize[1] + 0] == 0):
                x-=3
            elif (mainmap.core[(tempenemies[i].pos[0]+10)/mainmap.tilesize[0]-0][(tempenemies[i].pos[1]-30)/mainmap.tilesize[1] + 0] == 0):
              tempenemies[i].velocity = -13
            else:
              tempenemies[i].dirt()
              tempenemies[i].active = 0
			#for christ's sake, don't edit anything in these 4 ifs. these check to see if the agent needs to jump over a pit
            if tempenemies[i].onGround & (tempenemies[i].pos[1] < (mainmap.dim[1]*mainmap.tilesize[1] - mainmap.tilesize[1]*2)):
              if (mainmap.core[(tempenemies[i].pos[0]+10)/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 0] == 0) & (mainmap.core[(tempenemies[i].pos[0]+10)/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 1] == 0) & (mainmap.core[(tempenemies[i].pos[0]+10)/mainmap.tilesize[0]-0][tempenemies[i].pos[1]/mainmap.tilesize[1] + 2] == 0):
                if (mainmap.core[(tempenemies[i].pos[0]+20)/mainmap.tilesize[0]][tempenemies[i].pos[1]/mainmap.tilesize[1]-1] == 0):
                  if abs(character.pos[1] - tempenemies[i].pos[1]) < 2*mainmap.tilesize[1]:
                    tempenemies[i].velocity = -17
                    tempenemies[i].spawnpos = tempenemies[i].pos
			  
        y+= tempenemies[i].velocity
      if (y <= (mainmap.dim[1]*mainmap.tilesize[1]-1*mainmap.tilesize[1])) & (y >= 0):
        tempenemies[i].move((x,y))
      else:
        tempenemies[i].type = "Erased" #for some reason tempenemies[i].kill(over) was causing a crash, I have no idea why.
  
#print() is slow; waiting for it to finish in a main function takes too long.
#  Cue multithreading.
class multiprinter(threading.Thread):
  def __init__(self, string):
    threading.Thread.__init__(self)
    self.string=string
  def run(self):
    print(self.string)
    
def tadd(t1, t2):
  return ((t1[0]+t2[0]), (t1[1]+t2[1]))
