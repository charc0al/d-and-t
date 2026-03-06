#created 10/09/09

#modified 10/17/09 -DS

import pygame, sys, os
from pygame.locals import *



def setup_sound():
	pygame.mixer.init()
	channels = pygame.mixer.get_num_channels()
	pygame.mixer.set_num_channels(channels)
	
	pygame.mixer.set_reserved(2)
	#possibly not needed, but if there are needed sfx, can use first 2 channels and will not be played over or stopped

def close_sound():
	pygame.mixer.quit()

class sfx(object):
	def __init__(self, name):
		self.name = pygame.mixer.Sound(name)

	def play(self, loops = 0):
          self.name.play()


def bg_load(song):
	pygame.mixer.music.load(song)

def bg_play(loops = -1, volume = 1.0):
	pygame.mixer.music.set_volume(volume)
	pygame.mixer.music.play(loops)

def bg_change(new, loops = -1, volume = 1.0, queued=None):
	pygame.mixer.music.stop()
	pygame.mixer.music.load(new)
	pygame.mixer.music.set_volume(volume)
	pygame.mixer.music.play(loops)
	if queued!=None:
		pygame.mixer.music.queue(queued)
		#possibly use queue if we want linked songs, if not keep like this since constantly looping same song

def bg_stop():
	pygame.mixer.music.stop()
	
def bg_pause():
	pygame.mixer.music.pause()

def bg_resume():
	pygame.mixer.music.resume()

