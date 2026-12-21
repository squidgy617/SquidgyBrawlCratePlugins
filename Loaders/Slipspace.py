__author__ = "Squidgy"

# Automatically add a rimlight to a selected material and all materials that share a shader with it
# Texture is pulled from Resources folder unless user selects the (Choose) option

from SquidLib import *

def generateSlipspace(sender, event_args):
	generateSlipspaceNodes(BrawlAPI.SelectedNode)

def disableEnemies(sender, event_args):
	disableEnemyNodes(BrawlAPI.SelectedNode)

def defaultMemoryEnemies(sender, event_args):
	defaultAllEnemyMemory(BrawlAPI.SelectedNode)

def defaultQueueMaxEnemies(sender, event_args):
	defaultAllEnemyQueueMax(BrawlAPI.SelectedNode)

def defaultFrequencyEnemy(sender, event_args):
	defaultEnemyFrequency(BrawlAPI.SelectedNode)

def defaultItemsEnemies(sender, event_args):
	defaultAllEnemyItemId(BrawlAPI.SelectedNode)

def bindSpawners(sender, eveng_args):
	bindSpawnersToModel(BrawlAPI.SelectedNode)
	

BrawlAPI.AddContextMenuItem(MDL0Wrapper, "", "Generate Slipspace nodes", None, ToolStripMenuItem("Generate Slipspace Nodes", None, generateSlipspace))
BrawlAPI.AddContextMenuItem(MDL0Wrapper, "", "Disable all enemies", None, ToolStripMenuItem("Disable all enemies", None, disableEnemies))
BrawlAPI.AddContextMenuItem(MDL0Wrapper, "", "Set all enemy memory to default", None, ToolStripMenuItem("Set all enemy memory to default", None, defaultMemoryEnemies))
BrawlAPI.AddContextMenuItem(MDL0Wrapper, "", "Set all enemy max-in-queue values to default", None, ToolStripMenuItem("Set all enemy max-in-queue values to default", None, defaultQueueMaxEnemies))
BrawlAPI.AddContextMenuItem(MDL0Wrapper, "", "Set all enemy item IDs to default", None, ToolStripMenuItem("Set all enemy item IDs to default", None, defaultItemsEnemies))
BrawlAPI.AddContextMenuItem(MDL0BoneWrapper, "", "Set enemy frequency to default", None, ToolStripMenuItem("Set enemy frequency to default", None, defaultFrequencyEnemy))
BrawlAPI.AddContextMenuItem(MDL0BoneWrapper, "", "Bind spawners model data", None, ToolStripMenuItem("Bind spawners to model data", None, bindSpawners))