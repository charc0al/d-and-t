#created 9/23/09  -JL
#modified 10/8/09  -JL
#modified 10/12/09  -JL
#modified 10/13/09  -JL
#modified 10/14/09  -JL
#modified 10/15/09  -JL
#modified 10/16/09  -JL
#modified 10/17/09  -JL
#modified 10/19/09  -JL
#modified 10/20/09  -JL
#modified 2/2/09  -JL



#notes:
#
#Sprite has major changes to deal with the camera. Nothing that should break
#  other code, in theory.
#Sprite.posn() returns Sprite.pos- use for data encapsulation instead of direct
#  access to Sprite.pos
#
#########



import pygame, pickle
from pygame.locals import *

#look for reference back to importer,globals.

class SpriteMaker(object):
  #makes new sprites with some defaults; used to cut down the number of parameter that need to be passed.
  def __init__(self, dirtyin, dirty_rin):
      self.dirty=dirtyin
      self.dirty_rects=dirty_rin
  #def __del__(self):

  def make(self, image, pos, frames=1, enemy_type="None", overlapable=[]):#buugy
      imgMaster = image.convert()
      self.size = ((64,64))
      self.offset = ((0,0), (0,64), (0,128), (0,192), (0,256), (0,320), (0,384), (0, 448), (0, 512), (0, 576), (0, 640))
      SpriteList=[]
      for i in range(frames):
          tmpImg = imgMaster.subsurface(Rect((self.offset[i]), (64,64)))
          tmpImg.set_colorkey((255,0,255))
          tmpImgs = tmpImg.get_bounding_rect()
          s = pygame.Surface(tmpImgs.size, 0, tmpImg)
          s.fill((255,0,255))
          s.set_colorkey((255,0,255))
          s.blit(tmpImg, (0,0), tmpImgs)
          SpriteList.append(s)
      
      #print SpriteList
      #r=image.get_bounding_rect()
      #s=pygame.Surface((r.w, r.h), 0, image)
      #s.fill(image.get_colorkey())
      #s.set_colorkey(image.get_colorkey())
      #s.blit(image, (0,0), r)
      return Sprite(pos, self.dirty, self.dirty_rects, SpriteList, overlapable, enemy_type)#changed


#self, pos, dirtyin, dirty_rin, initvel, Spritelist=[], drag=(0,0), tvel=60, physics=False, mrange=1000, overlapable=[], mirror=False

  def make_proj(self, image, pos, initvel, drag=(0,0), tvel=60, physics=False, mrange=1000, frames=1, overlapable=[], mirror=False):#buugy
    imgMaster = image.convert()
    self.size = ((64,64))
    self.offset = ((0,0), (0,64), (0,128), (0,192), (0,256), (0,320), (0,384), (0, 448), (0, 512), (0, 576), (0, 640))
    SpriteList=[]
    for i in range(frames):
        tmpImg = imgMaster.subsurface(Rect((self.offset[i]), (64,64)))
        tmpImg.set_colorkey((255,0,255))
        tmpImgs = tmpImg.get_bounding_rect()
        s = pygame.Surface(tmpImgs.size, 0, tmpImg)
        s.fill((255,0,255))
        s.set_colorkey((255,0,255))
        s.blit(tmpImg, (0,0), tmpImgs)
        SpriteList.append(s)
    
    #print "PROJECTILE: ", pos, self.dirty, self.dirty_rects, SpriteList
    #r=image.get_bounding_rect()
    #s=pygame.Surface((r.w, r.h), 0, image)
    #s.fill(image.get_colorkey())
    #s.set_colorkey(image.get_colorkey())
    #s.blit(image, (0,0), r)
    return Projectile(pos, self.dirty, self.dirty_rects, initvel, SpriteList, drag, tvel, physics, mrange, overlapable, mirror)

  def make_player(self, image, pos,frames=1, overlapable=[]):

    imgMaster = image.convert()
    self.size = ((64, 64))
    self.offset = ((0,0), (0,64), (0,128), (0,192), (0,256), (0,320), (0,384), (0, 448), (0, 512), (0, 576), (0, 640))
    SpriteList=[]
    for i in range(frames):
        tmpImg = imgMaster.subsurface(Rect((self.offset[i]), (64,64)))
        tmpImg.set_colorkey((255,0,255))
        tmpImgs = tmpImg.get_bounding_rect()
        s = pygame.Surface(tmpImgs.size, 0, tmpImg)
        s.fill((255,0,255))
        s.set_colorkey((255,0,255))
        s.blit(tmpImg, (0,0), tmpImgs)
        SpriteList.append(s)
        
    #print SpriteList    

    #r=ImgList.get_bounding_rect()
    #s=pygame.Surface((r.w, r.h), 0, image)
    #s.fill(image.get_colorkey())
    #s.set_colorkey(image.get_colorkey())
    #s.blit(image, (0,0), r)
    return Player(pos, self.dirty, self.dirty_rects, SpriteList, overlapable)
    

#add animation later
#pass collidelist on move() to get a list collisions from overlappable objects
class Sprite(object):

  def __init__(self, pos, dirtyin, dirty_rin, SpriteList=[], overlapable=[], otype=None, mirror=False):
    #self.image=image
    self.pos=pos
    self.overlapable=overlapable
    self.dirty=dirtyin
    self.dirty_rects=dirty_rin
    self.mirror=mirror
    self.containing_lists=[]
    self.active=0 #active frame of animation to be blitted
    self.direction=0
    self.spawnpos=pos
    self.onGround=1
    self.velocity=0
    if type(SpriteList)!=list:
        self.sList=[SpriteList]#HACK
    else:
        self.sList=SpriteList
    self.type=otype


  def __del__(self):
    #print "deleted ", self.pos
    self.image=None
    self.pos=None
    self.overlapable=[]
    self.dirty=[]
    self.dirty_rects=[]
    self.mirror=None
    self.sList=[]
    


  def update(self, screen, offset=(0,0)):
    self.dirty_rects.append(self.sList[0].get_rect())#changed
    if self.direction == 0:#changed
      screen.blit(pygame.transform.flip(self.sList[self.active-1], 1, 0), (self.pos[0]-offset[0], self.pos[1]-offset[1]))#changed
    else:#changed
      screen.blit(self.sList[self.active], (self.pos[0]-offset[0], self.pos[1]-offset[1]))#changed
    #using sList in blit makes error "TypeError: 'pygame.Surface' object is unsubscriptable

  #def flip(self):
    
    
  def move(self, tpos, collidelist=None):
    self.dirty.append(self)
    #temp=self.sList[self.active].get_bounding_rect()
    #temp.topleft=self.pos
    #self.dirty_rects.append(temp)
    self.pos=tpos
    if(self.overlapable!=[]):
      self.dirty.extend(self.testcollide(self.overlapable, collidelist))

  def moveb(self, tpos, collidelist=None):
    self.move((tpos[0], tpos[1]+self.dim()[1]), collidelist)

  #use to force a redraw next frame; faster than moving to same spot
  def dirt(self):
    self.dirty.append(self)
    #print self.active, self.sList
    #print self.posn()
    temp=self.sList[self.active-1].get_bounding_rect()
    temp.topleft=self.posn()
    self.dirty_rects.append(temp)

  
  def addlist(self, li):
    li.append(self)
    self.containing_lists.append(li)

  def addlists(self, lis):
    for li in lis:
      self.addlist(li)

  def kill(self, over=None):
    if (self.type == "Robot1") or (self.type == "Pirate1") or (self.type == "Ninja1") or (self.type == "Agent1"):
      self.type = "Dead"
      self.spawnpos = self.pos
      self.velocity = -10
      for key in over.keys():
        if self in over[key]:
          over[key].remove(self)
    else:
      temp=self.sList[self.active].get_rect()
      temp.topleft=self.posn()
      self.dirty_rects.append(temp)
      self.dirt()


      for l in self.containing_lists:
        l.remove(self)
      while self.containing_lists!=[]:
        self.containing_lists.pop()
      while self.overlapable!=[]:
        x=self.overlapable.pop()
        try:
          x.overlapable.remove(self)
        except ValueError:
          pass
      for key in over.keys():
        if self in over[key]:
          over[key].remove(self)
    #self.dirty=None
    #self.dirty_rects=None


  #pass collidelist on move() to get a list collisions from overlappable objects
  def testcollide(self, collist, collidelist=None):
    currect=self.sList[self.active].get_bounding_rect()
    currect.topleft=self.pos
    hitlist=[]
    for sprt in collist:
      temp=sprt.rect()
      temp.topleft=sprt.posn()
      if currect.colliderect(temp):
        hitlist.append(sprt)
    #print hitlist
    if collidelist!=None:
      collidelist.append(sprt)
    return hitlist #return list of collisions

  def collide(self, target, currect=None, collidelist=None):
    if currect==None:
      currect=self.sList[self.active].get_rect()
    tarrect=target.sList[self.active].get_rect()
    if currect.colliderect(tarrect):
      if collidelist!=None:
        collidelist.append(target)
      return True
    return False

  def rect(self):
    return self.sList[self.active].get_bounding_rect()
  def posn(self):
    return self.pos
  def posb(self):
    return self.sList[0].get_rect().bottomleft
  def posc(self):
    return (self.pos[0]+(self.sList[0].get_rect().w/2), self.pos[1]+(self.sList[0].get_rect().h/2))#changed
  def dim(self):
    return (self.sList[self.active].get_bounding_rect().w, self.sList[0].get_bounding_rect().h)#changed

  #temporary function that does whatever test needs to be done at the moment
  def test(self):
    print(self.containing_lists)
   # return str(self.image.get_rect()) + "  " + str(self.image.get_bounding_rect())
      
class Player(Sprite):
  def __init__(self, pos, dirty, dirty_rects, SpriteList=[], overlapable=[]):
    Sprite.__init__(self, pos, dirty, dirty_rects, SpriteList, overlapable)
    self.velocity=[0,0]#hack
    self.onGround=0
    #self.direction=0#0 for left, 1 for right
    self.health=100
  def __del__(self):
    Sprite.__del__(self)
    self.velocity=None
    self.onGround=None
    self.direction=None
    self.health=None
  def getdirect(self):
    return self.direction
  def setdirect(self, direction):
    self.direction=direction


#self, pos, dirtyin, dirty_rin, SpriteList=[], overlapable=[], mirror=False
class Projectile(Sprite):
  def __init__(self, pos, dirtyin, dirty_rin, initvel, Spritelist=[], drag=(0,0), tvel=60, physics=False, mrange=1000, overlapable=[], mirror=False):#, anim=[], explosion=[]):
    #print Spritelist
    Sprite.__init__(self, pos, dirtyin, dirty_rin, Spritelist, overlapable, mirror)
    self.vel=initvel
    self.physics=physics
    self.drag=drag
    self.tvel=tvel
    self.mrange=mrange
    #self.anim=anim
    #self.explosion=explosion
  def ranger(self, movement):
    self.mrange-=movement
    if self.mrange<=0:
      return True
    return False

class Map(object):

  def __init__(self, dimensions, background, tilesize, spritesize, player, screen):
    self.dim=dimensions
    srect=screen.get_rect()
    self.window=(srect.w/tilesize[0], srect.h/tilesize[1])
    self.background=background
    self.tiles=[]
    self.tilesize=tilesize
    self.spritesize=spritesize
    self.enemies=[] #?
    self.offset=[0, 0] #the camera function should deal with this later- for now, use this when figuring out the difference between map coordinates and screen coordinates. Currently in pixels, but it might have to change.
    self.playerbox=(64, 48) #size of invisible box in which the player can move without altering the camera.
    self.player=player #reference to player stored internally for reference
    self.redraw=False
    #camspeed- number of additional pixels to jump per camera shift;
    #  lower values produce smoother animation, but are slower.
    #  Tweak as needed; currently produces artifacts if >0.
    self.camspeed=0
    self.hackloader=None
    self.name=None
    self.backgroundi=None
    self.music=None
    self.sound=None
    

    #generate 0-filled array
    self.core=[]
    for i in range(self.dim[0]):
      self.core.append( self.gen_col(self.dim[1]) )

  def save(self, filename, enemies, powerups):
    """templist=[]
    print powerups
    while powerups!=[]:
      temp=powerups.pop()
      templist.append(temp)
      try:
        while True:
          i=powerups.index(temp)
          powerups.remove(i)
      except ValueError:
        pass
    powerups=templist
    print powerups"""
    f=open(filename, "w")
    pickle.dump("v3", f)
    pickle.dump(self.dim, f)
    pickle.dump(self.core, f)
    #print self.enemies
    templist=enemies
    pickle.dump([(e.posn(), e.type) for e in templist], f)
    templist=powerups
    pickle.dump([(e.posn(), e.type) for e in templist], f)
    pickle.dump(self.player.posn(), f)
    pickle.dump(self.backgroundi, f)
    pickle.dump(self.music, f)
    pickle.dump(self.sound, f)
    f.close()

  def load(self, filename, loadimgf=None, sgen=None, graphics_list=None, typedict=None, over=None):
    with open(filename, "rb") as f:  # Open the file in binary mode
        temp = pickle.load(f)
        if temp == "v2" or temp == "v3":
            self.dim = pickle.load(f)
            v2 = True
            if temp == "v3":
                v3 = True
            else:
                v3 = False
        else:
            self.dim = temp
            v2 = False
            v3 = False
        self.core = pickle.load(f)
        # TODO: enemy handler goes here
        templist = pickle.load(f)
        if v2 == True:
            for temp in typedict["indexlists"]:
                while temp != [] and temp != [self.player]:
                    if temp[0] != self.player:
                        temp.pop(0)
                    else:
                        temp.pop(1)
            for key in over.keys():
                if key != "indexlists":
                    temp = over[key]
                    while temp != []:
                        temp.pop()
            # over.clear()
            over.update({"active": [], "powerups": []})
            for s in templist:
                # print s, typedict[s[1]]
                temps = sgen.make(loadimgf(graphics_list[typedict[s[1]][0]], (255, 0, 255))[0], s[0],
                                  typedict[s[1]][1])
                temps.type = s[1]
                temps.addlists(typedict[s[1]][2])
                over["active"].append(temps)

            templist = pickle.load(f)
        # if v2==True:
        for s in templist:
            # print s, typedict[s[1]]
            temps = sgen.make(loadimgf(graphics_list[typedict[s[1]][0]], (255, 0, 255))[0], s[0],
                              typedict[s[1]][1])
            temps.type = s[1]
            temps.addlists(typedict[s[1]][2])
            over["active"].append(temps)
            over["powerups"].append(temps)

        # del temp
        self.player.move(pickle.load(f))
        self.player.health = 100
        self.name = filename
        if v3 == True:
            self.backgroundi = pickle.load(f)
            self.music = pickle.load(f)
            self.sound = pickle.load(f)
            self.hackloader = "Obvious exits are north, south, and Dennis"

    

  def gen_col(self, y):
    temp=[]
    for i in range(y):
      temp.append(0)
    return temp

  def getoff(self):
    return self.offset
  
  def must_redraw(self):
    return self.redraw

  def redrawn(self):
    self.redraw=False

  def get(self, loc):
    i, j = int(loc[0]), int(loc[1])
    return self.core[i][j]

  def set(self, loc, val):
    self.core[loc[0]][loc[1]]=val

  def collide(self, sprite):
    #simple, but gets within 1 pixel of perfect square detect
    #replace with hitbox rect version later for sub-tile sprites

    xtile=sprite.posn()[0]/self.tilesize[0]
    ytile=sprite.posn()[1]/self.tilesize[1]
    if self.core[xtile][ytile]>0 or self.core[xtile+1][ytile]>0 or self.core[xtile][ytile+1]>0 or self.core[xtile+1][ytile+1]>0:
      return True
    return False

  def adv_collide(self, sprite, d, start=0, end=0):
    #d- direction of collision- UDLR=>1234
    #start, end- offsets for collision box
    #eg. 10, 10 -> ten pixel shift; 10, -10 -> ten pixel shortening 
    ##################################
    #return
    ##################################
    if d==1:
      r=pygame.Rect(sprite.posn()[0]+start, sprite.posn()[1]-1, sprite.dim()[0]+end, 1)
    elif d==2:
      r=pygame.Rect(sprite.posn()[0]+start, sprite.posn()[1]+sprite.dim()[1], sprite.dim()[0]+end, 1)
    elif d==3:
      r=pygame.Rect(sprite.posn()[0]-1, sprite.posn()[1]+start, 1, sprite.dim()[1]+end)
    elif d==4:
      r=pygame.Rect(sprite.posn()[0]+sprite.dim()[0], sprite.posn()[1]+start, 1, sprite.dim()[1]+end)

    #print sprite.posn(), sprite.dim(), " box: ", r.x, ",", r.y, " ", r.w, ",", r.h 
    #pygame.draw.rect(screen, pygame.Color(0,0,0), Rect(r.left-self.offset[0], r.top-self.offset[1], r.w, r.h), 3)
    xtile=r.left/self.tilesize[0]
    ytile=r.top/self.tilesize[1]

    #print xtile, ytile
    xscan=(sprite.dim()[0]%self.tilesize[0])+2
    yscan=(sprite.dim()[1]%self.tilesize[1])+2

    maprects=[]
    for i in range(3):
      i+=xtile-1
      if i<0 or i>=self.dim[0]:
        continue
      for j in range(3):
        j+=ytile-1
        if j<0 or j>=self.dim[1]:
          continue
        #print i, j
        if self.get((i, j))>0:
          maprects.append(pygame.Rect(i*self.tilesize[0], j*self.tilesize[1], self.tilesize[0], self.tilesize[1]))
    #print "testrect: ", r.topleft, r.size
    #for tempr in maprects:
    #  print tempr.topleft, tempr.size

    if r.collidelist(maprects)!=-1:
      return True
    return False
        


#FINSH!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!1

    #r.collidelist()


  def camera(self, screen):
    #camera
    #seems to have issues decreasing index, detecting upper bounds
    tempx=0
    tempy=0
    tempref=screen.get_rect().centerx + self.offset[0]
    curpos=self.player.posc()#(self.player.posc()[0]-self.offset[0], self.player.posc()[1]-self.offset[1])

    #print curpos
    #print tempref

    if (tempref - self.playerbox[0]) > curpos[0]:
      tempx=(tempref - self.playerbox[0]) - curpos[0] + self.camspeed
    elif (tempref + self.playerbox[0]) < curpos[0]:
      tempx=(tempref + self.playerbox[0]) - curpos[0] - self.camspeed

    tempref=screen.get_rect().centery + self.offset[1]
    #print tempref
    if (tempref - self.playerbox[1]) > curpos[1]:
      tempy=(tempref - self.playerbox[1]) - curpos[1] + self.camspeed
    elif (tempref + self.playerbox[1]) < curpos[1]:
      tempy=(tempref + self.playerbox[1]) - curpos[1] - self.camspeed

    if not (tempx==0 and tempy==0):
      self.redraw=True

    self.offset[0]-=tempx
    self.offset[1]-=tempy

    return self.redraw

    #print screen.get_rect().centerx
    #print screen.get_rect().centery
    #print tempx
    #print tempy
    #print self.offset
    #print self.player.posn()

  def draw(self, screen):
    corx = int(self.offset[0] / self.tilesize[0])
    cory = int(self.offset[1] / self.tilesize[1])
    if corx <= 0:
        corx = 0
    elif corx + self.window[0] > self.dim[0]:
        corx = self.dim[0] - (self.window[0] + 1)
    if cory <= 0:
        cory = 0
    elif cory + self.window[1] > self.dim[1]:
        cory = self.dim[1] - (self.window[1] + 1)

    corx = max(0, corx)  # Ensure corx is not negative
    cory = max(0, cory)  # Ensure cory is not negative

    for i in range(int(corx), int(corx + self.window[0] + 2)):
        for j in range(int(cory), int(cory + self.window[1] + 2)):
            if i < self.dim[0] and j < self.dim[1]:
                temp = self.get((i, j))
                if temp != 0:
                    screen.blit(
                        self.tiles[temp - 1],
                        ((i * self.tilesize[0]) - self.offset[0], (j * self.tilesize[1]) - self.offset[1])
                    )

class overgroups(object):
  def __init__(self):
    self.core=[]
    self.labels=[]
  def new(self, label):
    try:
      i=self.core.index([])
      labels[i]=label
      return i
    except ValueError:
      self.core.append([])
      self.labels.append(label)
      return len(self.core)-1

  def add(self, index, item):
    self.core[index].append(item)

  def subgroup(self, index, item):
    l=self.core[index][:]
    l.remove(item)
    return l

  def group(self, index):
    return self.core[index][:]

  def getlabel(self, label):
    try:
      return label.index(label)
    except ValueError:
      return -1

  def clean(self, item):
    for li in self.core:
      if item in li:
        li.remove(item)

  def cleanup(self):
    for l in self.core:
      while l!=[]:
        l.pop()
    while self.core!=[]:
      self.core.pop()
    while self.label!=[]:
       self.label.pop()
