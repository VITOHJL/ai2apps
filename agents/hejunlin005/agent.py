#Auto genterated by Cody
import os
import json
import base64
import urllib.parse
import importlib
from session import trimJSON
##{1HIRHBGQ60MoreImports#
##}1HIRHBGQ60MoreImports#

true=True
false=False
undefined=None
pathLib= os.path
agentURL= pathLib.abspath(__file__)
basePath=pathLib.dirname(agentURL)

##{1HIRHBGQ60StartDoc#
##}1HIRHBGQ60StartDoc#
##----------------------------------------------------------------------------
async def agent(session):
	execInput=None
	context, globalContext = None, None
	self = None
	__Ln = session.language or "CN"
	Ask, Echo = None, None
	##{1HIRHBGQ60LocalVals#
	##}1HIRHBGQ60LocalVals#
	
	
	def parseAgentArgs(input):
		execInput=input
		##{1HIRHBGQ60ParseArgs#
		##}1HIRHBGQ60ParseArgs#
	
	##{1HIRHBGQ60PreContext#
	##}1HIRHBGQ60PreContext#
	globalContext = session.globalContext
	context = {}
	##{1HIRHBGQ60PostContext#
	##}1HIRHBGQ60PostContext#
	agent,segs = None, {}
	
	async def Ask_exec(input):#//:1IFBKTHI30
		tip="Input anything..."
		tipRole="assistant"
		prompt=undefined
		placeholder=""
		text=""
		result=""
		if tip:
			await session.addChatText(tipRole,tip,{})
		result=await session.askChatInput({"type":"input","prompt":prompt,"placeholder":placeholder,"text":text})
		await session.addChatText("user",result,{})
		return {"seg":Echo,"result":(result),"preSeg":"1IFBKTHI30","outlet":"1IFBKTHI31"}
	segs["Ask"]=Ask={
		"exec":Ask_exec,
		"name":"Ask",
		"jaxId":"1IFBKTHI30",
		"url":"Ask@"+agentURL
	}
	
	async def Echo_exec(input):#//:1IFBKSKGN0
		result=input
		opts={}
		role="assistant"
		content=input
		await session.addChatText(role,content,opts)
		return {"seg":Ask,"result":(result),"preSeg":"1IFBKSKGN0","outlet":"1IFBKTHI32"}
	segs["Echo"]=Echo={
		"exec":Echo_exec,
		"name":"Echo",
		"jaxId":"1IFBKSKGN0",
		"url":"Echo@"+agentURL
	}
	
	async def execAgent(input):
		result = None
		parseAgentArgs(input)
		##{1HIRHBGQ60PreEntry#
		##}1HIRHBGQ60PreEntry#
		result = {"seg":Ask,"input":input}
		##{1HIRHBGQ60PostEntry#
		##}1HIRHBGQ60PostEntry#
		return result
	agent = {
		"isAIAgent": true,
		"session": session,
		"name": "agent",
		"url": agentURL,
		"baseDir": basePath,
		"autoStart": true,
		"jaxId": "1HIRHBGQ60",
		"context": context,
		"livingSeg": None,
		"execChat": execAgent,
		##{1HIRHBGQ60MoreAgentAttrs#
		##}1HIRHBGQ60MoreAgentAttrs#
	}
	##{1HIRHBGQ60PostAgent#
	##}1HIRHBGQ60PostAgent#
	return agent
##{1HIRHBGQ60ExCodes#
##}1HIRHBGQ60ExCodes#

ChatAPI=[{
	"def":{
		"name": "agent",
		"description": "这是一个AI代理。",
		"parameters":{
			"type": "object",
			"properties":{
			}
		}
	},
	"agent": agent
}]

default=agent
__all__=["default","agent","ChatAPI"]
""">>>CodyExport
let ChatAPI,Exports;
ChatAPI=[{
	def:{
		name: "agent",
		description: "这是一个AI代理。",
		parameters:{
			type: "object",
			properties:{
			}
		}
	},
	agent: true
}];

return {api:ChatAPI,export:Exports};
>>>CodyExport"""
#Cody Project Doc
#{
#	"type": "docfile",
#	"def": "DocAIAgent",
#	"jaxId": "1HIRHBGQ60",
#	"attrs": {
#		"editObjs": {
#			"jaxId": "1HIRHBM1Q0",
#			"attrs": {}
#		},
#		"agent": {
#			"jaxId": "1HIRHBM1R0",
#			"attrs": {}
#		},
#		"entry": "GetInput",
#		"autoStart": "true",
#		"inBrowser": "true",
#		"debug": "true",
#		"apiArgs": {
#			"jaxId": "1HIRHBM1R4",
#			"attrs": {}
#		},
#		"localVars": {
#			"jaxId": "1HIRHBM1R1",
#			"attrs": {}
#		},
#		"context": {
#			"jaxId": "1HIRHBM1R2",
#			"attrs": {}
#		},
#		"globalMockup": {
#			"jaxId": "1HIRHBM1R3",
#			"attrs": {}
#		},
#		"segs": {
#			"attrs": [
#				{
#					"type": "aiseg",
#					"def": "askChat",
#					"jaxId": "1IFBKTHI30",
#					"attrs": {
#						"id": "Ask",
#						"viewName": "",
#						"label": "",
#						"x": "140",
#						"y": "100",
#						"desc": "这是一个AISeg。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1IFBKTHI50",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1IFBKTHI51",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"tip": "Input anything...",
#						"tipRole": "Assistant",
#						"placeholder": "",
#						"text": "",
#						"file": "false",
#						"showText": "true",
#						"outlet": {
#							"jaxId": "1IFBKTHI31",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1IFBKSKGN0"
#						}
#					},
#					"icon": "chat.svg"
#				},
#				{
#					"type": "aiseg",
#					"def": "output",
#					"jaxId": "1IFBKSKGN0",
#					"attrs": {
#						"id": "Echo",
#						"viewName": "",
#						"label": "",
#						"x": "355",
#						"y": "100",
#						"desc": "这是一个AISeg。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1IFBKTHI52",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1IFBKTHI53",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"role": "Assistant",
#						"text": "#input",
#						"outlet": {
#							"jaxId": "1IFBKTHI32",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1IFBKT8UI0"
#						}
#					},
#					"icon": "hudtxt.svg"
#				},
#				{
#					"type": "aiseg",
#					"def": "connector",
#					"jaxId": "1IFBKT8UI0",
#					"attrs": {
#						"id": "",
#						"label": "New AI Seg",
#						"x": "475",
#						"y": "190",
#						"outlet": {
#							"jaxId": "1IFBKTHI54",
#							"attrs": {
#								"id": "Outlet",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1IFBKTBJ40"
#						},
#						"dir": "R2L"
#					},
#					"icon": "arrowright.svg",
#					"isConnector": true
#				},
#				{
#					"type": "aiseg",
#					"def": "connector",
#					"jaxId": "1IFBKTBJ40",
#					"attrs": {
#						"id": "",
#						"label": "New AI Seg",
#						"x": "160",
#						"y": "190",
#						"outlet": {
#							"jaxId": "1IFBKTHI55",
#							"attrs": {
#								"id": "Outlet",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1IFBKTHI30"
#						},
#						"dir": "R2L"
#					},
#					"icon": "arrowright.svg",
#					"isConnector": true
#				}
#			]
#		},
#		"desc": "这是一个AI代理。",
#		"exportAPI": "true",
#		"exportAddOn": "false",
#		"addOnOpts": ""
#	}
#}