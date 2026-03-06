#graphics test

#v0.076

#Jonathan Lutes
#9/2/09

#modified 9/9/09  -JL 
#modified 9/14/09 -JL
#modified 9/15/09 -JL
#modified 9/16/09 -JL
#modified 9/17/09 -JL
#modified 9/22/09 -JL
#modified 9/23/09 -JL
#modified 10/19/09 -JL
#merged code from DS 10/19/09  -JL
#merged code from CM 10/20/09  -JL
#modified 10/20/09  -JL


#Now broken into multiple files; map/sprite in objects.py, main loop functions into game.py. May seperate each function into a file later so it's easier for multiple people to work on.



#usage notes:
#
#  S key currently plays a sound
#  arrow keys move
#  X key shoots
#  R key resets, if run from main.py; otherwise exits

#notes
#
#try doing per-pixel collision to find bounds on real sprite, and then create a rect for it. possibly save for quick loading
#try updating movement in blocks
#switch out of update() ASAP!
#
#check dirty list for duplicates before updating if artifacts appear!
#
#Fix all "#hack"s later

import pygame, sys, os, string, random
from pygame.locals import *
import game, objects, sound
#objects need to be semi-global
from objects import *


def load_img(name, key=None):
  path=os.path.join("graphics", name)
  try:
    image=pygame.image.load(path)
  except (pygame.error, message):
    print("graphics load error:", name)

  image=image.convert()
  if key != None:
    if key==-1:
      key=image.get_at((0,0))
    image.set_colorkey(key, RLEACCEL)
  return image, image.get_rect()


def load_snd(name):
  class No_sound_fallback:
    def play(self): pass
  if not pygame.mixer:
    return No_sound_fallback

  path=os.path.join("sound", name)
  try:
    sound=pygame.mixer.Sound(path)
  except (pygame.error, message):
    print ("sound load error: ", name)
  return sound


    
    
class Game(object):
  
  
  def StarWars_izer(self, filename, screen, keystate):
        ####STAR WARS####
        
    #keystate=[]
    limiter=pygame.time.Clock()
    
    
    linelimit=28
    f=open(filename, "r")
    bigstring=f.read()
    f.close()
    wordlist=[]
    i=0
    while i<len(bigstring):
      j=i
      while bigstring[i] not in string.whitespace:
        i+=1
        #print i, bigstring[i]
      if i==j:
        i+=1

      tempword=bigstring[j:i]
      if tempword!="" and tempword[0] not in string.whitespace:
        wordlist.append(tempword)

    #print wordlist
    i=0
    linelist=[]
    line=""
    for word in wordlist:
      if i+len(word)<linelimit:
        line=line+" "+word
        i+=len(word)+1
      else:
        linelist.append(line)
        line=word
        i=len(word)+1
    linelist.append(line)

    #print linelist
        
    bufferw=10
    scroll=[]
    for line in linelist:
      scroll.append(pygame.font.Font(None, 65).render(line, True, pygame.Color(255,255,0)))
    tempback=pygame.Surface(screen.get_rect().size, 0, screen)
    tempback.fill((0,0,0))
    random.seed()
    for i in range(100):
      x=int(tempback.get_rect().w*random.random())
      y=int(tempback.get_rect().h*random.random())
      tempback.set_at((x,y), (255,255,255))
      

    done=False
    pos=screen.get_rect().h
    center=screen.get_rect().centerx
    while done==False:
      game.input(pygame.event.get(), keystate)
      limiter.tick(60)
      temppos=pos
      screen.blit(tempback, (0,0))
      for line in scroll:
        screen.blit(line, (center-(line.get_rect().w/2), temppos))
        temppos+=line.get_rect().h+bufferw
      pos-=1
      pygame.display.flip()
      if temppos<=0:
        done=True
      while K_RETURN in keystate:
            game.input(pygame.event.get(), keystate)
            if K_RETURN in keystate:
              done=True
      
  def run(self):
    finished=False

    if not pygame.font: print("Font support not found")
    if not pygame.mixer: print("Sound support not found")
  
    #core globals
    dirty=[] #list of modfied sprites
    dirty_rects=[] #list of modiefed rects
    keystate=[] #list of keys that are down
    tilesize=(64, 64) #global, constant, important. Once finalized, should be left alone.

    background=None
    mainmap=None
    



    #load these from files later
    graphics_list=["player.bmp", "robot.bmp", "Grayblock.bmp", "W4.bmp", "Coin.bmp", "pirate.bmp", "ninja.bmp", "agent.bmp", "safe.bmp"] #, "TileTester.bmp"]
    background_list=["Robot_bg.bmp", "pirate_background.bmp", "ninja_background.bmp", "washington background.bmp", "Suburbia.bmp", "startup_screen.bmp", "victory_screen.bmp"]
    sfx_list=["coin.ogg", "frogger_hop.ogg", "syringegun_shoot.ogg", "static.ogg", "gentlemen.ogg", "coin.ogg", "You Are A Pirate.ogg"]
    bg_list=["Warriors_Wizards.ogg", "Playing With Danger.ogg", "Right Behind You.ogg", "He's a Pirate.ogg", "Katamari.ogg"]
    key_list=[]
    tile_list=["Grayblock.bmp", "Grayblock_row.bmp", "Grayblock_column.bmp", "ninja_tile.bmp", "ninja_tile_branch.bmp", "pirate_tile_center.bmp", "pirate_tile_left.bmp", "pirate_tile_right.bmp"]
    hud_list=["Healthbar.bmp"]

    #setup groups
    sprites=[]  #pygame.sprite.RenderUpdates() #used as a temp variable for now; will improve later
    sounds=[] #list of all sounds
    background_music=[]
    tempenemies=[]
    projectiles=[]
    powerups=[]
    hud=[]




    #os.path.join(<directory>, <file>)

    pygame.init()
    sound.setup_sound()

    #load sounds
    for snd in sfx_list:
      sounds.append(sound.sfx(os.path.join("sound",snd)))

    for bg in bg_list:
      background_music.append(os.path.join("sound",bg))
	
    #creates classes for sfx and bg, replace with list later
    sound.bg_load(background_music[2])

    #can start music anywhere
    sound.bg_play()

    window=pygame.display.set_mode((640, 480), 0, 32)
    pygame.display.set_caption("Death and Taxes")#"Stick Warrior")
    screen=pygame.display.get_surface()
    #character=pygame.image.load(Filelist[0])
    #character, garbage=load_img(graphics_list[0], (255, 0, 255)) #add color key later

    sgen=SpriteMaker(dirty, dirty_rects)

    case_image=load_img(graphics_list[5], (255,0,255))[0] #hack
    r=case_image.get_bounding_rect()
    s=pygame.Surface((r.w, r.h), 0, case_image)
    s.fill(case_image.get_colorkey())
    s.set_colorkey(case_image.get_colorkey())
    s.blit(case_image, (0,0), r)
    case_image=s


    regular_image=load_img(graphics_list[0])[0] #hack
    #r=regular_image.get_bounding_rect()
    #s=pygame.Surface((r.w, r.h), 0, regular_image)
    #s.fill(regular_image.get_colorkey())
    #s.set_colorkey(regular_image.get_colorkey())
    #s.blit(regular_image, (0,0), r)
    #regular_image=s
    #character initilaizes static variable in class
    
    character=sgen.make_player(regular_image, (128,0), 10)

###############################################

    over={}#=objects.overgroups()
    object_types=[((lambda pos: sgen.make(load_img(graphics_list[1], (255,0,255))[0], pos)), [sprites, tempenemies], 1), ((lambda pos: sgen.make(load_img(graphics_list[4], (255,0,255))[0], pos)), [sprites, powerups], 4)]

    ################################################

    #typedict: indexed by typename, contains:
    #graphics_list image index
    #frame number
    #list of containing lists
    typedict={"Robot1":(1, 7, [sprites, tempenemies]), "Coin":(4, 1, [sprites, powerups]), "Pirate1":(5, 3, [sprites, tempenemies]), "Ninja1":(6, 2, [sprites, tempenemies]), "Agent1":(7,10, [sprites, tempenemies]), "Pirateexit":(8,1, [sprites, powerups]), "Ninjaexit":(8,1, [sprites, powerups]), "Robotexit":(8,1, [sprites, powerups]), "DCexit":(8,1, [sprites, powerups]), "Endexit":(8,1, [sprites, powerups]), "indexlists":[sprites, tempenemies, powerups, projectiles]}

    #print typedict

    """
    badguy=sgen.make(load_img(graphics_list[1], (255,0,255))[0], (320, 320), 7)
    badguy2=sgen.make(load_img(graphics_list[1], (255,0,255))[0], (500, 35), 7)
    coin=sgen.make(load_img(graphics_list[4], (255,0,255))[0], (400, 200))
    """
    character.addlists([sprites])

    """
    badguy.type="Robot1"
    badguy2.type="Robot1"
    coin.type="Coin"
	
    badguy.addlists([sprites, tempenemies])
    badguy2.addlists([sprites, tempenemies])
    coin.addlists([sprites, powerups])
    """

    #i=over.new("active")
    #for s in [character, badguy, badguy2, coin]:
    #  over.add(i, s)
    over.update({"active":[]})

    #print over.group(i)

    """
    temp=[character, badguy, badguy2, coin]
    for s in temp:
      temp2=temp[ : ]
      temp2.remove(s)
      s.overlapable=temp2"""

    #coin.overlapable=over.group(i)

    #i=over.new("powerup")
    #over.add("powerup", coin)
    over.update({"powerup":[]})
    """
    badguy.overlapable.extend([character, badguy2])
    badguy2.overlapable.extend([character, badguy])
    character.overlapable.extend([badguy, badguy2])

    powerups.append(coin)
    """
    background=load_img(background_list[0])[0]




    #tempenemies.extend([badguy, badguy2])



    #setup map
    tempbackground=0
    tempmusic=0
    tempsound=None
    mainmap=Map((200, 200), load_img(background_list[tempbackground])[0], tilesize, tilesize, character, screen)
    mainmap.backgroundi=tempbackground
    mainmap.sound=tempsound
    mainmap.music=tempmusic
    for t in tile_list:
      temp = load_img(t)[0]
      temp.set_colorkey((255,0,255))
      mainmap.tiles.append(temp)
    for i in range(mainmap.dim[0]):
      mainmap.set((i, 7), 1)
    for i in range(mainmap.dim[1]):
      mainmap.set((0, i), 1)
      mainmap.set((mainmap.dim[0]-1, i), 1)
    mainmap.set((3, 5), 1)
    mainmap.set((5, 6), 1)
    mainmap.set((7, 6), 1)

   # print mainmap.core


    #setup HUD
    for h in hud_list:
      temp=load_img(h)[0]
      temp.set_colorkey((255,0,255))
      hud.append(temp)
      


    #setup for loop
    screen.blit(mainmap.background, (0,0))
    #assume that there is always at least one sprite in list
    for sprt in sprites:
      sprt.update(screen)
    pygame.display.flip()

    limiter=pygame.time.Clock()



    ##########            TEMPS          ##########

    move_rate=4
    #there may be a better way, but this makes it easy to see if it's playing
    channels=[pygame.mixer.Channel(0)]

    xrepeat=0
    attack_length=0
    jump_length=0
    character.onGround=0

    ################################################



    """menu=True
    selection=0
    menucommands=["Map 1", "Map 2", "Map 3","Edit", "Exit"]
    menulist=[]
    for m in menucommands:
      menulist.append(pygame.font.Font(None, 65).render(m, True, pygame.Color(0,0,0)))
      #menulist=[pygame.font.Font(None, 65).render("Continue", True, pygame.Color(0,0,0)), pygame.font.Font(None, 65).render("Exit", True, pygame.Color(0,0,0))]
    vdist=40

    mwait=0

    tempscreen=pygame.Surface(screen.get_rect().size, 0, screen)
    tempscreen.blit(screen, (0,0))
    effect=pygame.Surface(screen.get_rect().size, SRCALPHA, screen)
    effect.fill((0,0,0,128))
    tempscreen.blit(effect, (0,0))
    menuw=0
    for s in menulist:
      tw= s.get_rect().w
      if tw>menuw:
        menuw=tw
    backrect=pygame.Rect(0, 0, menuw+32, (( len(menulist)+1 )*vdist )+32 )
    effect=pygame.Surface(backrect.size, SRCALPHA, screen)
    effect.fill((255,255,255,128))
    backrect.center=screen.get_rect().center
          
    selectionrect=pygame.Rect(0, 0, menuw, vdist)
    selections=pygame.Surface(selectionrect.size, SRCALPHA, screen)
    selections.fill((255,255,255,128))

          #dot=pygame.Surface((1,1), 0)###
          #dot.fill((255, 0, 0))###


    while menu:
      limiter.tick(60)
      game.input(pygame.event.get(), keystate)

      screen.blit(tempscreen, (0,0))

      screen.blit(effect, backrect)



      if len(menulist)%2!=0:
        initoffset=-((vdist/2)+(vdist*(len(menulist)/2)))
      else:
        initoffset=-vdist*((len(menulist))/2)

      screen.blit(selections, (screen.get_rect().centerx-(menuw/2), (screen.get_rect().centery+initoffset)+(vdist*selection) ))

      for item in menulist:
        screen.blit(item, (screen.get_rect().centerx-(item.get_rect().w/2), screen.get_rect().centery+initoffset))
        initoffset+=vdist

            

      pygame.display.flip()


      if mwait==0:
        if K_DOWN in keystate:
          if selection >= len(menulist)-1:
            selection=0
          else:
            selection+=1
          mwait=5
        elif K_UP in keystate:
          if selection <= 0:
            selection=len(menulist)-1
          else:
            selection-=1
            mwait=5

      else:
        mwait-=1
            
      if K_RETURN in keystate:
        if menucommands[selection]=="Exit":
          sys.exit()
        elif menucommands[selection]=="Map 1":
          mainmap.load("robot.map", load_img, sgen, graphics_list, typedict, over)
          menu=False
          mainmap.redraw=True
          sound.bg_change(background_music[0])
        elif menucommands[selection]=="Map 2":
          mainmap.load("pirate.map", load_img, sgen, graphics_list, typedict, over)
          menu=False
          mainmap.redraw=True
          sound.bg_change(background_music[3], 0)
        elif menucommands[selection]=="Map 3":
          mainmap.load("dc.map", load_img, sgen, graphics_list, typedict, over)
          menu=False
          mainmap.redraw=True
          sound.bg_change(background_music[1])
          sounds[4].play()
        elif menucommands[selection]=="Edit":
          menu=False
          mainmap.redraw=True


          while K_RETURN in keystate:
            game.input(pygame.event.get(), keystate)"""

    mainmap.hackloader="robot.map"



    """
    ####STAR WARS####

    """
    

    #print wordlist
    self.StarWars_izer("story.txt", screen, keystate)
    #splash screen#
    splash=True
    blink = 0
    while splash:
      blink+=1
      screen.blit(load_img(background_list[5], (255,0,255))[0], (0,0))
      text=pygame.font.Font(None, 65).render("Press Enter to Start", True, pygame.Color(255,255,255))
      r=text.get_rect()
      r.topleft=game.tadd(screen.get_rect().center, mainmap.getoff())
      dirty_rects.append(r)
      if blink < 40:
        screen.blit(text, (screen.get_rect().center[0]-200, screen.get_rect().center[1]+50))
      elif blink >= 60:
        blink = 0
      pygame.display.flip()
      game.input(pygame.event.get(), keystate)
      while K_RETURN in keystate:
            game.input(pygame.event.get(), keystate)
            if K_RETURN in keystate:
              splash=False
              
    robotimg_timer=0
    tempback=pygame.Surface(screen.get_rect().size, 0, screen)
    tempback.fill((0,0,0))
    #while robotimg_timer < 100000:


    #################################################
    player_timer = 0
    enemy_timer = 0
    anim_delay = 6
    finished = False
    #hack

    #new thread?
    while True:
      limiter.tick(60)
      player_timer = player_timer + 1
      enemy_timer = enemy_timer + 1
      if xrepeat>0:
        xrepeat-=1

      if character.posn()[1]>=tilesize[1]*mainmap.dim[1]:#HACK
        mainmap.load(mainmap.name, load_img, sgen, graphics_list, typedict, over)
        mainmap.hackloader=None
        mainmap.redraw=True

      if False:#attack_length>0:
        if attack_length==1:
          character.dirt()
          tpos=game.tadd(character.posn(), (0, character.image.get_rect().h))
          character.image=regular_image
          character.move(game.tadd(tpos, (0, -character.image.get_rect().h)))
        else:
          character.dirt()
          tpos=game.tadd(character.posn(), (0, character.image.get_rect().h))
          character.image=case_image
          character.move(game.tadd(tpos, (0, -character.image.get_rect().h)))
        
        attack_length-=1
      move=[0,0]
      game.input(pygame.event.get(), keystate)
      if keystate!=[]:
        if K_RIGHT in keystate:
          character.velocity[0]=move_rate
          character.setdirect(1)
          if character.active < 8:#changed, change delay to vary speed of animation
            if character.active > 6:
              character.dirt()
              character.active = 1
            elif player_timer > anim_delay:
              character.dirt()
              character.active = character.active + 1
          player_timer = 0
            


          #character.active = 0
          #need delay to change to stand frame and slow animation speed
        elif K_LEFT in keystate:
          character.velocity[0]= -move_rate
          character.setdirect(0)#changed
          if character.active<8:
            if character.active > 6:#changed, change delay to vary speed of animation 
              character.dirt()
              character.active = 1
            elif player_timer > anim_delay:
              character.dirt()
              character.active = character.active + 1
              player_timer = 0
        #if ((K_RIGHT not in keystate) and (K_LEFT not in keystate)):
        else:
          character.velocity[0]=0

        if K_DOWN in keystate:
          character.velocity[1] = character.velocity[1] + 1 #fastfalling, of a sort
        elif K_UP in keystate:
          if abs(character.velocity[1])>0:
            character.onGround=0
          if character.onGround==1:
            if jump_length==0:
              character.dirt()#changed
              character.active=9#changed
              character.velocity[1]-= 20 #jump, currently works in midair.
              sounds[1].play()
              character.onGround=0
          jump_length=5  

        if K_x in keystate and xrepeat<=0:

          if character.getdirect()==1:#<hack>
            vel=(20, 0)
          else:
            vel=(-20, 0)
          proj=sgen.make_proj(load_img(graphics_list[3], (255,0,255))[0], game.tadd(character.posn(), (5,15)), vel)#changed
          proj.addlists([projectiles, sprites])
          character.dirt()#changed
          character.active=7#changed
          player_timer=0#changed
          #dirty.append(proj)
          #dirty_rects.append(proj.rect())
          proj.dirt()
          xrepeat=20
          attack_length=10
          sounds[2].play()#</hack>
    
        #if K_s in keystate:
          #sounds[0].play()

        if K_r in keystate:
          """sprites=[]
          dirty=[]
          dirty_rects=[]
          screen=None
          mainmap=None
          character=None
          tempenemies=[]
          projectiles=[]
          powerups=[]
          sounds=[]"""
#screen, dirty_rects, dirty, mainmap, sprite
#character, tempenemies, mainmap, sprites, projectiles, powerups, sounds
          mainmap.load(mainmap.name, load_img, sgen, graphics_list, typedict, over)
          mainmap.hackloader=None
          mainmap.redraw=True

        if K_1 in keystate:
          continue

        if K_p in keystate:
          pause=True
          text=pygame.font.Font(None, 65).render("Pause", True, pygame.Color(0,0,0))
          r=text.get_rect()
          r.topleft=game.tadd(screen.get_rect().center, mainmap.getoff())
          dirty_rects.append(r)
          screen.blit(text, (screen.get_rect().center[0]+1, screen.get_rect().center[1]+1))
          #screen.blit(pygame.font.Font(None, 65).render("Pause", True, pygame.Color(0,0,0)), screen.get_rect().center)
          pygame.display.flip()
          while K_p in keystate:
            game.input(pygame.event.get(), keystate)
          while pause:
            game.input(pygame.event.get(), keystate)
            if K_p in keystate:
              while K_p in keystate:
                game.input(pygame.event.get(), keystate)
              pause=False

        #editor
        if K_e in keystate:
          """hijacks the line of execution, effectively pausing the game to
          modify the core data structures. rewrites a lot of the main gameloop
          in hackish ways"""
          edit=True
          temps=pygame.Surface(tilesize, 0, screen)
          temps.set_colorkey(character.sList[0].get_colorkey())
          temps.fill((255,255,0))
          temps.fill((255,0,255), pygame.Rect(2, 2, tilesize[0]-4, tilesize[1]-4))
          player_backup=mainmap.player
          t_player=sgen.make_player(temps, (0,0))
          mainmap.player=t_player
          t_index=0
          t_index2=0
          t_limit2=len(typedict)-2#typedict has an extra reference entry
          t_limit=len(mainmap.tiles)
          t_pos=(game.tadd(player_backup.posn(), (-(player_backup.posn()[0]%mainmap.tilesize[0]), -(player_backup.posn()[1]%mainmap.tilesize[1]))))
          t_wait=0
          swait=5
          text=pygame.font.Font(None, 24).render("Edit mode", True, pygame.Color(0,0,0))
          r=text.get_rect()
          preview_rect=pygame.Rect((0, 32), tilesize)
          spreview_rect=pygame.Rect((screen.get_rect().width-tilesize[0], 32), tilesize)
          itemlist=list(typedict.keys())
          itemlist.remove("indexlists")
          gcache=load_img(graphics_list[typedict[itemlist[t_index2]][0]], (255,0,255))[0].subsurface(pygame.Rect((0,0),(64,64)))

          while K_e in keystate:
            game.input(pygame.event.get(), keystate)
          while edit:
            limiter.tick(60)
            game.input(pygame.event.get(), keystate)
            preview_rect.topleft=game.tadd((0, 32), mainmap.getoff())
            #spreview_rect.topleft=game.tadd(spreview_rect.topleft, mainmap.getoff())
            dirty_rects.extend([r, preview_rect, spreview_rect])
            t_player.move(t_pos)
            #print sprites
            for loop_s in sprites:
              #print loop_s
              loop_s.dirt()
            game.render(screen, dirty_rects, dirty, mainmap, sprites, hud, False)
            screen.blit(text, (0,0))
            if t_index > 0:
              screen.blit(mainmap.tiles[t_index-1], (0, 32))
            screen.blit(gcache, spreview_rect.topleft)
            pygame.display.flip()


#load_img(graphics_list[5], (255,0,255))[0]

            if t_wait == 0:
              if K_UP in keystate:
                if t_pos[1]>0:
                  t_pos=game.tadd(t_pos, (0, -tilesize[1]))
                  t_wait=swait
              elif K_DOWN in keystate:
                if (t_pos[1]/tilesize[1])<(mainmap.dim[1]-1):
                  t_pos=game.tadd(t_pos, (0, tilesize[1]))
                  t_wait=swait
              if K_LEFT in keystate:
                if t_pos[0]>0:
                  t_pos=game.tadd(t_pos, (-tilesize[0], 0))
                  t_wait=swait
              if K_RIGHT in keystate:
                if (t_pos[0]/tilesize[0])<(mainmap.dim[0]-1):
                  t_pos=game.tadd(t_pos, (tilesize[0], 0))
                  t_wait=swait

              if K_PAGEUP in keystate:
                if t_index<t_limit:
                  t_index+=1
                else:
                  t_index=0
                t_wait=swait
                dirty_rects.append(preview_rect)
              elif K_PAGEDOWN in keystate:
                if t_index>0:
                  t_index-=1
                else:
                  t_index=t_limit
                t_wait=swait
                dirty_rects.append(preview_rect)
   

              #typedict={"Robot1":(1, 7, [sprites, tempenemies]), "Coin":(4, 1, [sprites, powerups]), "indexlists":[sprites, tempenemies, powerups, projectiles]}
              if K_RIGHTBRACKET in keystate:
                if t_index2<t_limit2:
                  t_index2+=1
                else:
                  t_index2=0
                gcache=load_img(graphics_list[typedict[itemlist[t_index2]][0]], (255,0,255))[0].subsurface(pygame.Rect((0,0),(64,64)))
                if itemlist[t_index2]=="DCexit":
                  tempsur=pygame.font.Font(None, 24).render("D.C.", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                elif itemlist[t_index2]=="Pirateexit":
                  tempsur=pygame.font.Font(None, 24).render("Arrrr", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                elif itemlist[t_index2]=="Ninjaexit":
                  tempsur=pygame.font.Font(None, 24).render("Ninja", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                elif itemlist[t_index2]=="Robotexit":
                  tempsur=pygame.font.Font(None, 24).render("Robot", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                elif itemlist[t_index2]=="Endexit":
                  tempsur=pygame.font.Font(None, 24).render("End", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))

                t_wait=swait
                dirty_rects.append(spreview_rect)
              elif K_LEFTBRACKET in keystate:
                if t_index2>0:
                  t_index2-=1
                else:
                  t_index2=t_limit2-1
                  gcache=load_img(graphics_list[typedict[itemlist[t_index2]][0]], (255,0,255))[0].subsurface(pygame.Rect((0,0),(64,64)))

                if itemlist[t_index2]=="DCexit":
                  tempsur=pygame.font.Font(None, 24).render("D.C.", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                elif itemlist[t_index2]=="Pirateexit":
                  tempsur=pygame.font.Font(None, 24).render("Arrrr", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                elif itemlist[t_index2]=="Ninjaexit":
                  tempsur=pygame.font.Font(None, 24).render("Ninja", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                elif itemlist[t_index2]=="Robotexit":
                  tempsur=pygame.font.Font(None, 24).render("Robot", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                elif itemlist[t_index2]=="Endexit":
                  tempsur=pygame.font.Font(None, 24).render("End", True, pygame.Color(0,0,0))
                  gcache.blit(tempsur, (0,0))
                t_wait=2*swait
                dirty_rects.append(spreview_rect)
                  
              
              if K_DELETE in keystate:
                t_r=[]
                for t_s in sprites:
                  if (t_s.posn()[0]>=mainmap.player.posn()[0] and t_s.posn()[0]<(mainmap.player.posn()[0]+mainmap.tilesize[0])) and (t_s.posn()[1]>=mainmap.player.posn()[1] and t_s.posn()[1]<(mainmap.player.posn()[1]+mainmap.tilesize[1])):
                    t_r.append(t_s)
                    
                if mainmap.player in t_r:
                  t_r.remove(mainmap.player)
                if player_backup in t_r:
                  t_r.remove(player_backup)
                print(t_r)
                for t_s2 in t_r:
                  print(t_s2.type)
                  print(t_s2.posn(), mainmap.player.posn())
                  t_s2.kill(over)
                t_wait=swait
                   
          
              if K_INSERT in keystate:
                #WRITE!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
                temps=sgen.make(load_img(graphics_list[typedict[itemlist[t_index2]][0]], (255,0,255))[0], mainmap.player.posn(), typedict[itemlist[t_index2]][1])
                temps.type=itemlist[t_index2]
                temps.addlists(typedict[itemlist[t_index2]][2])
                over["active"].append(temps)
                if "powerups" in typedict[itemlist[t_index2]][2]:
                  over["powerups"].append(temps)
                t_wait=3*swait
                
              
              if K_s in keystate:
                verytemp_player=mainmap.player
                mainmap.player=player_backup
                mainmap.save("map.map", tempenemies, powerups)
                mainmap.player=verytemp_player
                wait=60
              if K_l in keystate:
                verytemp_player=mainmap.player
                mainmap.player=player_backup
                mainmap.load("map.map", load_img, sgen, graphics_list, typedict, over)
                mainmap.player=verytemp_player
                wait=60
            else:
              t_wait-=1

            #print t_index
            if K_SPACE in keystate:
              mainmap.set((t_pos[0]/tilesize[0], t_pos[1]/tilesize[1]), t_index)
            
            if K_e in keystate:
              while K_e in keystate:
                game.input(pygame.event.get(), keystate)
              mainmap.player=player_backup
              mainmap.camera(screen)
              edit=False
          
        if K_ESCAPE in keystate:
          menu=True
          selection=0
          menucommands=["Continue", "Robot", "Pirate", "Ninja", "DC", "Exit"]
          menulist=[]
          for m in menucommands:
            menulist.append(pygame.font.Font(None, 65).render(m, True, pygame.Color(0,0,0)))
          #menulist=[pygame.font.Font(None, 65).render("Continue", True, pygame.Color(0,0,0)), pygame.font.Font(None, 65).render("Exit", True, pygame.Color(0,0,0))]
          vdist=40

          mwait=0

          tempscreen=pygame.Surface(screen.get_rect().size, 0, screen)
          tempscreen.blit(screen, (0,0))
          effect=pygame.Surface(screen.get_rect().size, SRCALPHA, screen)
          effect.fill((0,0,0,128))
          tempscreen.blit(effect, (0,0))
          menuw=0
          for s in menulist:
            tw= s.get_rect().w
            if tw>menuw:
              menuw=tw
          backrect=pygame.Rect(0, 0, menuw+32, (( len(menulist)+1 )*vdist )+32 )
          effect=pygame.Surface(backrect.size, SRCALPHA, screen)
          effect.fill((255,255,255,128))
          backrect.center=screen.get_rect().center
          
          selectionrect=pygame.Rect(0, 0, menuw, vdist)
          selections=pygame.Surface(selectionrect.size, SRCALPHA, screen)
          selections.fill((255,255,255,128))

          #dot=pygame.Surface((1,1), 0)###
          #dot.fill((255, 0, 0))###


          while K_ESCAPE in keystate:
            game.input(pygame.event.get(), keystate)
          while menu:
            limiter.tick(60)
            game.input(pygame.event.get(), keystate)

            screen.blit(tempscreen, (0,0))

            screen.blit(effect, backrect)



            if len(menulist)%2!=0:
              initoffset=-((vdist/2)+(vdist*(len(menulist)/2)))
            else:
              initoffset=-vdist*((len(menulist))/2)

            screen.blit(selections, (screen.get_rect().centerx-(menuw/2), (screen.get_rect().centery+initoffset)+(vdist*selection) ))

            for item in menulist:
              screen.blit(item, (screen.get_rect().centerx-(item.get_rect().w/2), screen.get_rect().centery+initoffset))
              initoffset+=vdist

            

            pygame.display.flip()


            if mwait==0:
              if K_DOWN in keystate:
                if selection >= len(menulist)-1:
                  selection=0
                else:
                  selection+=1
                mwait=5
              elif K_UP in keystate:
                if selection <= 0:
                  selection=len(menulist)-1
                else:
                  selection-=1
                mwait=5

            else:
              mwait-=1
            
            if K_RETURN in keystate:
              if menucommands[selection]=="Continue":
                menu=False
                mainmap.redraw=True
              elif menucommands[selection]=="Exit":
                sys.exit()
              elif menucommands[selection]=="Robot":
                mainmap.load("robot.map", load_img, sgen, graphics_list, typedict, over)
                menu=False
                mainmap.redraw=True
                sound.bg_change(background_music[2])
                self.StarWars_izer("robot.txt", screen, keystate)
              elif menucommands[selection]=="Pirate":
                mainmap.load("pirate.map", load_img, sgen, graphics_list, typedict, over)
                menu=False
                #sounds[6].play()
                mainmap.redraw=True
                sound.bg_change(background_music[2])
                self.StarWars_izer("pirate.txt", screen, keystate)
                sound.bg_change(background_music[3])
              elif menucommands[selection]=="DC":
                mainmap.load("dc.map", load_img, sgen, graphics_list, typedict, over)
                menu=False
                #sounds[4].play()
                mainmap.redraw=True
                sound.bg_change(background_music[2])
                self.StarWars_izer("dc.txt", screen, keystate)
                sound.bg_change(background_music[1])
              elif menucommands[selection]=="Ninja":
                mainmap.load("ninja.map", load_img, sgen, graphics_list, typedict, over)
                menu=False
                mainmap.redraw=True
                sound.bg_change(background_music[2])
                self.StarWars_izer("ninja.txt", screen, keystate)
            sound.bg_change(background_music[4])

            while K_RETURN in keystate:
              game.input(pygame.event.get(), keystate)

            if K_ESCAPE in keystate:
              while K_ESCAPE in keystate:
                game.input(pygame.event.get(), keystate)
              menu=False
              mainmap.redraw=True
      #cases for no keys
      else:
        character.velocity[0]=0



      #move[1] = move[1] + character.velocity[1]
      #character.move( (character.pos[0] + move[0], character.pos[1] + move[1]) )

      game.AI(character, tempenemies, mainmap, over, enemy_timer)
      game.physics(character, tempenemies, mainmap, sprites, projectiles, powerups, sounds, over)
      game.render(screen, dirty_rects, dirty, mainmap, sprites, hud)
      if mainmap.hackloader=="Done":
        splash=True
        mainmap.hackloader = None
        while splash:
          screen.blit(load_img(background_list[6], (255,0,255))[0], (0,0))
          text=pygame.font.Font(None, 25).render("Press Enter to Restart", True, pygame.Color(255,255,255))
          r=text.get_rect()
          r.topleft=game.tadd(screen.get_rect().center, mainmap.getoff())
          dirty_rects.append(r)
          if blink < 40:
            screen.blit(text, (screen.get_rect().center[0]-175, screen.get_rect().center[1]+35))
          pygame.display.flip()
          game.input(pygame.event.get(), keystate)
          if K_RETURN in keystate:
            mainmap.hackloader="robot.map"
            splash=False
      if mainmap.hackloader != None:
        if mainmap.hackloader=="Obvious exits are north, south, and Dennis":
          if mainmap.backgroundi!=None:
            mainmap.background=load_img(background_list[mainmap.backgroundi])[0]
          if mainmap.music!=None:
            sound.bg_change(background_music[mainmap.music])
          if mainmap.sound!=None:
            sounds[mainmap.sound].play()
          mainmap.hackloader=None
          mainmap.redraw=True
        else:
          temphack=mainmap.hackloader
          try:
            sound.bg_change(background_music[2])
            self.StarWars_izer(temphack[ : len(temphack)-3]+"txt", screen, keystate)
          except IOError:
            pass
          mainmap.hackloader=None
          mainmap.load(temphack, load_img, sgen, graphics_list, typedict, over)
          mainmap.redraw=True
           
        

      if character.health <= 0:
        mainmap.load(mainmap.name, load_img, sgen, graphics_list, typedict, over)
        mainmap.hackloader=None
        mainmap.redraw=True
      
      #print character.test()
      if jump_length > 0:
        jump_length-=1
      if player_timer > 6:#changed
        character.dirt()
        if character.velocity[1]>0:
          character.dirt()
          character.active=8
          player_timer=0
        elif character.velocity[1]<0:
          character.dirt()
          character.active=9
          player_timer=0
        else:
          character.dirt()
          character.active = 0
      #print pygame.mixer.music.get_busy()
      if pygame.mixer.music.get_busy() == False:
        sound.bg_change(background_music[0])
      if enemy_timer > 140:#changed
        enemy_timer = 0
 
#included so running gtest.py still works
if __name__ == "__main__":
  g=Game()
  g.run()
