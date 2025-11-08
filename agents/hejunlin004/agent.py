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
	TipStart, Input, Result, CallGPT = None, None, None, None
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
	
	async def TipStart_exec(input):#//:1IMGN8L3B0
		result=input
		opts={}
		role="assistant"
		content=(("你好，想聊点什么？") if(__Ln=="CN") else ("Hello, what would you like to chat about?"))
		await session.addChatText(role,content,opts)
		return {"seg":Input,"result":(result),"preSeg":"1IMGN8L3B0","outlet":"1IMGND9OT0"}
	segs["TipStart"]=TipStart={
		"exec":TipStart_exec,
		"name":"TipStart",
		"jaxId":"1IMGN8L3B0",
		"url":"TipStart@"+agentURL
	}
	
	async def Input_exec(input):#//:1IFBKTHI30
		tip=""
		tipRole="assistant"
		prompt=undefined
		placeholder=""
		text=""
		result=""
		if tip:
			await session.addChatText(tipRole,tip,{})
		result=await session.askChatInput({"type":"input","prompt":prompt,"placeholder":placeholder,"text":text})
		await session.addChatText("user",result,{})
		return {"seg":CallGPT,"result":(result),"preSeg":"1IFBKTHI30","outlet":"1IFBKTHI31"}
	segs["Input"]=Input={
		"exec":Input_exec,
		"name":"Input",
		"jaxId":"1IFBKTHI30",
		"url":"Input@"+agentURL
	}
	
	async def Result_exec(input):#//:1IFBKSKGN0
		result=input
		opts={}
		role="assistant"
		content=input
		await session.addChatText(role,content,opts)
		return {"seg":Input,"result":(result),"preSeg":"1IFBKSKGN0","outlet":"1IFBKTHI32"}
	segs["Result"]=Result={
		"exec":Result_exec,
		"name":"Result",
		"jaxId":"1IFBKSKGN0",
		"url":"Result@"+agentURL
	}
	
	async def CallGPT_exec(input):#//:1IMGNC0SP0
		prompt=None
		result=None
		
		opts={
			"mode":"gpt-4o-mini",
			"maxToken":2000,
			"temperature":0,
			"topP":1,
			"fqcP":0,
			"prcP":0,
			"secret":false,
			"responseFormat":"text"
		}
		chatMem=CallGPT.get("messages",[])
		seed=""
		if(seed):
			opts.seed=seed
		messages=[
			{"role":"system","content":"You are a smart assistant."},
		]
		prompt=input
		if(prompt):
			if not isinstance(prompt,str):
				prompt=json.dumps(prompt,indent=4)
			messages.append({"role":"user","content":prompt})
		result=await session.callSegLLM("CallGPT@"+agentURL,opts,messages,true)
		return {"seg":Result,"result":(result),"preSeg":"1IMGNC0SP0","outlet":"1IMGND9OT1"}
	segs["CallGPT"]=CallGPT={
		"exec":CallGPT_exec,
		"name":"CallGPT",
		"jaxId":"1IMGNC0SP0",
		"url":"CallGPT@"+agentURL
	}
	
	async def execAgent(input):
		result = None
		parseAgentArgs(input)
		##{1HIRHBGQ60PreEntry#
		##}1HIRHBGQ60PreEntry#
		result = {"seg":TipStart,"input":input}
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
#					"def": "output",
#					"jaxId": "1IMGN8L3B0",
#					"attrs": {
#						"id": "TipStart",
#						"viewName": "",
#						"label": "",
#						"x": "95",
#						"y": "135",
#						"desc": "这是一个AISeg。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1IMGND9P10",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1IMGND9P11",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"role": "Assistant",
#						"text": {
#							"type": "string",
#							"valText": "Hello, what would you like to chat about?",
#							"localize": {
#								"EN": "Hello, what would you like to chat about?",
#								"CN": "你好，想聊点什么？"
#							},
#							"localizable": true
#						},
#						"outlet": {
#							"jaxId": "1IMGND9OT0",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1IFBKTHI30"
#						}
#					},
#					"icon": "hudtxt.svg"
#				},
#				{
#					"type": "aiseg",
#					"def": "askChat",
#					"jaxId": "1IFBKTHI30",
#					"attrs": {
#						"id": "Input",
#						"viewName": "",
#						"label": "",
#						"x": "330",
#						"y": "135",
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
#						"tip": "",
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
#							"linkedSeg": "1IMGNC0SP0"
#						}
#					},
#					"icon": "chat.svg"
#				},
#				{
#					"type": "aiseg",
#					"def": "output",
#					"jaxId": "1IFBKSKGN0",
#					"attrs": {
#						"id": "Result",
#						"viewName": "",
#						"label": "",
#						"x": "755",
#						"y": "135",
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
#						"x": "870",
#						"y": "240",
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
#						"x": "360",
#						"y": "240",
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
#				},
#				{
#					"type": "aiseg",
#					"def": "callLLM",
#					"jaxId": "1IMGNC0SP0",
#					"attrs": {
#						"id": "CallGPT",
#						"viewName": "",
#						"label": "",
#						"x": "530",
#						"y": "135",
#						"desc": "执行一次LLM调用。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1IMGND9P12",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1IMGND9P13",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"platform": "\"OpenAI\"",
#						"mode": "gpt-4o-mini",
#						"system": "You are a smart assistant.",
#						"temperature": "0",
#						"maxToken": "2000",
#						"topP": "1",
#						"fqcP": "0",
#						"prcP": "0",
#						"messages": {
#							"attrs": []
#						},
#						"prompt": "#input",
#						"seed": "",
#						"outlet": {
#							"jaxId": "1IMGND9OT1",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1IFBKSKGN0"
#						},
#						"secret": "false",
#						"allowCheat": "false",
#						"GPTCheats": {
#							"attrs": []
#						},
#						"shareChatName": "",
#						"keepChat": "No",
#						"clearChat": "2",
#						"apiFiles": {
#							"attrs": []
#						},
#						"parallelFunction": "false",
#						"responseFormat": "text",
#						"formatDef": "\"\""
#					},
#					"icon": "llm.svg"
#				}
#			]
#		},
#		"desc": "这是一个AI代理。",
#		"exportAPI": "true",
#		"exportAddOn": "false",
#		"addOnOpts": ""
#	}
#}