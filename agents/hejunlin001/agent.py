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
	TipStart, Input, Result, SEG1J9BG164S0, SEG1J9BGFGM30, SEG1J9BI6BJ70, Result_1, SEG1J9BKLVKC0, SEG1J9BKNDAF0, Result_1_1 = None, None, None, None, None, None, None, None, None, None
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
	_agent,agent,segs = None, None, {}
	
	async def TipStart_exec(input):#//:1IMGN8L3B0
		result=input
		channel="Chat"
		opts={"txtHeader":_agent.get("name",_agent.get("showName",None)),"channel":channel}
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
		allowFile=(false) or False
		allowEmpty=(false) or false;
		askUpward=(false) or False
		text=""
		result=""
		if askUpward and tip:
			result=await session.askUpward(_agent,tip)
		else:
			if tip:
				await session.addChatText(tipRole,tip,{})
			result=await session.askChatInput({"type":"input","prompt":prompt,"placeholder":placeholder,"text":text,"allowFile":allowFile,"allowEmpty":allowEmpty})
			if isinstance(result, str):
				await session.addChatText("user",result,{})
			elif result.get("assets",None) and result.get("prompt",None):
				assets_text = "- - -\n".join(map(str, result.get('assets', [])))
				await session.addChatText("user",f"{result.get('prompt')}\n- - -\n{assets_text}",{"render":True})
			else:
				await session.addChatText("user",getattr(result,"text",None) or getattr(result,"prompt", None) or result)
		return {"seg":SEG1J9BGFGM30,"result":(result),"preSeg":"1IFBKTHI30","outlet":"1IFBKTHI31"}
	segs["Input"]=Input={
		"exec":Input_exec,
		"name":"Input",
		"jaxId":"1IFBKTHI30",
		"url":"Input@"+agentURL
	}
	
	async def Result_exec(input):#//:1IFBKSKGN0
		result=input
		channel="Chat"
		opts={"txtHeader":_agent.get("name",_agent.get("showName",None)),"channel":channel}
		role="assistant"
		content=input
		await session.addChatText(role,content,opts)
		return {"seg":SEG1J9BG164S0,"result":(result),"preSeg":"1IFBKSKGN0","outlet":"1IFBKTHI32"}
	segs["Result"]=Result={
		"exec":Result_exec,
		"name":"Result",
		"jaxId":"1IFBKSKGN0",
		"url":"Result@"+agentURL
	}
	
	async def SEG1J9BG164S0_exec(input):#//:1J9BG164S0
		callVO=None
		result=input
		revisedPrompt=""
		rsp=None
		dataURL=None
		mode="dall-e-3"
		prompt=input
		size="1024x1024"
		label="AI Picture:"
		seed=""
		callVO={"model":mode,"prompt":prompt,"size":size}
		if(seed):callVO["seed"]=seed
		rsp=await session.callAIDraw(callVO)
		if(rsp["code"]==200):
			result=rsp["img"]
			dataURL=f"data:image/jpeg;base64,{result}"
			await session.addChatText("assistant",label,{"image":dataURL})
			result=dataURL
		else:
			raise Exception("Error "+rsp["code"]+": "+(rsp["info"] or ""))
		return {"seg":SEG1J9BI6BJ70,"result":(result),"preSeg":"1J9BG164S0","outlet":"1J9BG4TEJ0"}
	segs["SEG1J9BG164S0"]=SEG1J9BG164S0={
		"exec":SEG1J9BG164S0_exec,
		"name":"SEG1J9BG164S0",
		"jaxId":"1J9BG164S0",
		"url":"SEG1J9BG164S0@"+agentURL
	}
	
	async def SEG1J9BGFGM30_exec(input):#//:1J9BGFGM30
		prompt=None
		result=None
		
		opts={
			"platform":"OpenAI",
			"mode":"gpt-4o-mini",
			"maxToken":2000,
			"temperature":0,
			"topP":1,
			"fqcP":0,
			"prcP":0,
			"secret":false,
			"responseFormat":"text"
		}
		chatMem=SEG1J9BGFGM30.get("messages",[])
		seed=""
		if(seed):
			opts.seed=seed
		messages=[
			{"role":"system","content":"请你担任一位专业的AI绘画提示词工程师。你的任务是将用户输入的一句简短描述，扩展成一段详细、丰富且结构清晰的文生图提示词。\n\n请遵循以下结构进行扩展，确保包含所有必要元素：\n\n1.  **主体深化**：明确并细化核心主体（如人物、动物、物体）的特征，包括外观、神态、动作、服饰等。\n2.  **场景构建**：描绘故事发生的环境、背景，包括地点、时间、天气、周遭物品等。\n3.  **氛围渲染**：定义画面的整体情绪和光线，如温馨的、神秘的、忧郁的；以及光照条件，如柔和的自然光、强烈的戏剧性灯光、霓虹光影等。\n4.  **风格与质感**：指定艺术风格（如照片级真实感、水彩画、赛博朋克、吉卜力动画风格）、画面质量（如8K分辨率、超详细、大师作品）以及材质质感。\n5.  **构图与视角**：描述画面的构图方式（如中心构图、对称构图、三分法）和拍摄视角（如俯视、仰视、特写、全景）。\n\n请用流畅的中文自然衔接这些元素，生成一段完整的描述。避免简单罗列关键词，而是将它们组织成富有画面感的语言。\n\n现在，请对用户输入的这句话进行扩展：“【在此处插入用户的一句话】”"},
		]
		prompt=input
		if(prompt):
			if not isinstance(prompt,str):
				prompt=json.dumps(prompt,indent=4)
			messages.append({"role":"user","content":prompt})
		result=await session.callSegLLM("SEG1J9BGFGM30@"+agentURL,opts,messages,true)
		return {"seg":Result,"result":(result),"preSeg":"1J9BGFGM30","outlet":"1J9BGMK2Q0"}
	segs["SEG1J9BGFGM30"]=SEG1J9BGFGM30={
		"exec":SEG1J9BGFGM30_exec,
		"name":"SEG1J9BGFGM30",
		"jaxId":"1J9BGFGM30",
		"url":"SEG1J9BGFGM30@"+agentURL
	}
	
	async def SEG1J9BI6BJ70_exec(input):#//:1J9BI6BJ70
		prompt=None
		result=None
		
		imageURL=input
		opts={
			"mode":"gpt-4o",
			"maxToken":2000,
			"temperature":0,
			"topP":1,
			"fqcP":0,
			"prcP":0,
			"secret":false
		}
		seed="";
		if(seed!=None):opts["seed"]=seed
		messages=[];
		prompt="描述一下这幅图片";
		if(prompt!=None):
			messages.append({"role":"user","content":[{"type":"text","text":prompt},{"type":"image_url","image_url":{"url":imageURL}}]});
		
		result=await session.callSegLLM("SEG1J9BI6BJ70@"+agentURL,opts,messages,true)
		return {"seg":Result_1,"result":(result),"preSeg":"1J9BI6BJ70","outlet":"1J9BI7OAN0"}
	segs["SEG1J9BI6BJ70"]=SEG1J9BI6BJ70={
		"exec":SEG1J9BI6BJ70_exec,
		"name":"SEG1J9BI6BJ70",
		"jaxId":"1J9BI6BJ70",
		"url":"SEG1J9BI6BJ70@"+agentURL
	}
	
	async def Result_1_exec(input):#//:1J9BI6T280
		result=input
		channel="Chat"
		opts={"txtHeader":_agent.get("name",_agent.get("showName",None)),"channel":channel}
		role="assistant"
		content=input
		await session.addChatText(role,content,opts)
		return {"seg":SEG1J9BKLVKC0,"result":(result),"preSeg":"1J9BI6T280","outlet":"1J9BI6T283"}
	segs["Result_1"]=Result_1={
		"exec":Result_1_exec,
		"name":"Result_1",
		"jaxId":"1J9BI6T280",
		"url":"Result_1@"+agentURL
	}
	
	async def SEG1J9BKLVKC0_exec(input):#//:1J9BKLVKC0
		prompt=None
		result=None
		
		opts={
			"platform":"OpenAI",
			"mode":"gpt-3.5-turbo",
			"maxToken":2000,
			"temperature":0,
			"topP":1,
			"fqcP":0,
			"prcP":0,
			"secret":false,
			"responseFormat":"text"
		}
		chatMem=SEG1J9BKLVKC0.get("messages",[])
		seed=""
		if(seed):
			opts.seed=seed
		messages=[
			{"role":"system","content":"高度总结内容"},
		]
		prompt=input
		if(prompt):
			if not isinstance(prompt,str):
				prompt=json.dumps(prompt,indent=4)
			messages.append({"role":"user","content":prompt})
		result=await session.callSegLLM("SEG1J9BKLVKC0@"+agentURL,opts,messages,true)
		return {"seg":Result_1_1,"result":(result),"preSeg":"1J9BKLVKC0","outlet":"1J9BKOFQD0"}
	segs["SEG1J9BKLVKC0"]=SEG1J9BKLVKC0={
		"exec":SEG1J9BKLVKC0_exec,
		"name":"SEG1J9BKLVKC0",
		"jaxId":"1J9BKLVKC0",
		"url":"SEG1J9BKLVKC0@"+agentURL
	}
	
	async def SEG1J9BKNDAF0_exec(input):#//:1J9BKNDAF0
		callVO=None
		result=input
		rsp=None
		mode="tts-1"
		text2Read=input
		voice="alloy"
		label="语音:"
		showBlock=true
		autoPlay=true
		callVO={"model":mode,"input":text2Read,"voice":voice};
		rsp=await session.callAITTS(callVO);
		if(rsp["code"]==200):
			result=rsp["mp3"]
			if(autoPlay):await session.addChatText("assistant",label,{"audio":result,"autoPlay":autoPlay});
		else:
			raise Exception("Error "+rsp.code+": "+(rsp["info"] if("info" in rsp) else ""))
		return {"seg":Input,"result":(result),"preSeg":"1J9BKNDAF0","outlet":"1J9BKOFQD1"}
	segs["SEG1J9BKNDAF0"]=SEG1J9BKNDAF0={
		"exec":SEG1J9BKNDAF0_exec,
		"name":"SEG1J9BKNDAF0",
		"jaxId":"1J9BKNDAF0",
		"url":"SEG1J9BKNDAF0@"+agentURL
	}
	
	async def Result_1_1_exec(input):#//:1J9BKNL9N0
		result=input
		channel="Chat"
		opts={"txtHeader":_agent.get("name",_agent.get("showName",None)),"channel":channel}
		role="assistant"
		content=input
		await session.addChatText(role,content,opts)
		return {"seg":SEG1J9BKNDAF0,"result":(result),"preSeg":"1J9BKNL9N0","outlet":"1J9BKNL9O1"}
	segs["Result_1_1"]=Result_1_1={
		"exec":Result_1_1_exec,
		"name":"Result_1_1",
		"jaxId":"1J9BKNL9N0",
		"url":"Result_1_1@"+agentURL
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
	_agent = agent = {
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
	isChatApi: true,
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
#		"showName": "",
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
#						"channel": "Chat",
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
#						"x": "385",
#						"y": "125",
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
#						"allowEmpty": "false",
#						"showText": "true",
#						"askUpward": "false",
#						"outlet": {
#							"jaxId": "1IFBKTHI31",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1J9BGFGM30"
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
#						"x": "970",
#						"y": "120",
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
#						"channel": "Chat",
#						"text": "#input",
#						"outlet": {
#							"jaxId": "1IFBKTHI32",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1J9BG164S0"
#						}
#					},
#					"icon": "hudtxt.svg"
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
#					"def": "connector",
#					"jaxId": "1J970KTSB0",
#					"attrs": {
#						"id": "",
#						"label": "New AI Seg",
#						"x": "915",
#						"y": "245",
#						"outlet": {
#							"jaxId": "1J970L1UO0",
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
#					"def": "aiDraw",
#					"jaxId": "1J9BG164S0",
#					"attrs": {
#						"id": "",
#						"viewName": "",
#						"label": "",
#						"x": "1215",
#						"y": "155",
#						"desc": "这是一个AISeg。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1J9BG4TEK0",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1J9BG4TEK1",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"prompt": "#input",
#						"seed": "",
#						"mode": "DALL-E 3",
#						"showImage": "true",
#						"size": "1024x1024",
#						"imgLabel": "AI Picture:",
#						"outlet": {
#							"jaxId": "1J9BG4TEJ0",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1J9BI6BJ70"
#						},
#						"method": "Draw"
#					},
#					"icon": "var_rgb.svg"
#				},
#				{
#					"type": "aiseg",
#					"def": "callLLM",
#					"jaxId": "1J9BGFGM30",
#					"attrs": {
#						"id": "",
#						"viewName": "",
#						"label": "",
#						"x": "595",
#						"y": "125",
#						"desc": "执行一次LLM调用。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1J9BGMK2U0",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1J9BGMK2U1",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"platform": "\"OpenAI\"",
#						"mode": "gpt-4o-mini",
#						"system": "请你担任一位专业的AI绘画提示词工程师。你的任务是将用户输入的一句简短描述，扩展成一段详细、丰富且结构清晰的文生图提示词。\n\n请遵循以下结构进行扩展，确保包含所有必要元素：\n\n1.  **主体深化**：明确并细化核心主体（如人物、动物、物体）的特征，包括外观、神态、动作、服饰等。\n2.  **场景构建**：描绘故事发生的环境、背景，包括地点、时间、天气、周遭物品等。\n3.  **氛围渲染**：定义画面的整体情绪和光线，如温馨的、神秘的、忧郁的；以及光照条件，如柔和的自然光、强烈的戏剧性灯光、霓虹光影等。\n4.  **风格与质感**：指定艺术风格（如照片级真实感、水彩画、赛博朋克、吉卜力动画风格）、画面质量（如8K分辨率、超详细、大师作品）以及材质质感。\n5.  **构图与视角**：描述画面的构图方式（如中心构图、对称构图、三分法）和拍摄视角（如俯视、仰视、特写、全景）。\n\n请用流畅的中文自然衔接这些元素，生成一段完整的描述。避免简单罗列关键词，而是将它们组织成富有画面感的语言。\n\n现在，请对用户输入的这句话进行扩展：“【在此处插入用户的一句话】”",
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
#							"jaxId": "1J9BGMK2Q0",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1IFBKSKGN0"
#						},
#						"stream": "true",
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
#				},
#				{
#					"type": "aiseg",
#					"def": "aiVision",
#					"jaxId": "1J9BI6BJ70",
#					"attrs": {
#						"id": "",
#						"viewName": "",
#						"label": "",
#						"x": "1275",
#						"y": "270",
#						"desc": "执行一次LLM调用。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1J9BI7OAO0",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1J9BI7OAO1",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"mode": "GPT-4o",
#						"temperature": "0",
#						"maxToken": "2000",
#						"topP": "1",
#						"fqcP": "0",
#						"prcP": "0",
#						"prompt": "描述一下这幅图片",
#						"seed": "",
#						"outlet": {
#							"jaxId": "1J9BI7OAN0",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1J9BI6T280"
#						},
#						"secret": "false",
#						"image": "#input"
#					},
#					"icon": "yulan.svg"
#				},
#				{
#					"type": "aiseg",
#					"def": "output",
#					"jaxId": "1J9BI6T280",
#					"attrs": {
#						"id": "Result_1",
#						"viewName": "",
#						"label": "",
#						"x": "1485",
#						"y": "290",
#						"desc": "这是一个AISeg。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1J9BI6T281",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1J9BI6T282",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"role": "Assistant",
#						"channel": "Chat",
#						"text": "#input",
#						"outlet": {
#							"jaxId": "1J9BI6T283",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1J9BKLVKC0"
#						}
#					},
#					"icon": "hudtxt.svg"
#				},
#				{
#					"type": "aiseg",
#					"def": "callLLM",
#					"jaxId": "1J9BKLVKC0",
#					"attrs": {
#						"id": "",
#						"viewName": "",
#						"label": "",
#						"x": "1600",
#						"y": "400",
#						"desc": "执行一次LLM调用。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1J9BKOFQE0",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1J9BKOFQE1",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"platform": "\"OpenAI\"",
#						"mode": "GPT-3.5",
#						"system": "高度总结内容",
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
#							"jaxId": "1J9BKOFQD0",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1J9BKNL9N0"
#						},
#						"stream": "true",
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
#				},
#				{
#					"type": "aiseg",
#					"def": "aiTTS",
#					"jaxId": "1J9BKNDAF0",
#					"attrs": {
#						"id": "",
#						"viewName": "",
#						"label": "",
#						"x": "1350",
#						"y": "610",
#						"desc": "这是一个AISeg。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1J9BKOFQE2",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1J9BKOFQE3",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"mode": "Open AI TTS-1",
#						"text": "#input",
#						"voice": "Alloy",
#						"ttsLabel": "语音:",
#						"showBlock": "true",
#						"autoPlay": "true",
#						"outlet": {
#							"jaxId": "1J9BKOFQD1",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1J970KTSB0"
#						}
#					},
#					"icon": "sound.svg"
#				},
#				{
#					"type": "aiseg",
#					"def": "output",
#					"jaxId": "1J9BKNL9N0",
#					"attrs": {
#						"id": "Result_1_1",
#						"viewName": "",
#						"label": "",
#						"x": "1400",
#						"y": "510",
#						"desc": "这是一个AISeg。",
#						"codes": "false",
#						"mkpInput": "$$input$$",
#						"segMark": "None",
#						"context": {
#							"jaxId": "1J9BKNL9N1",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"global": {
#							"jaxId": "1J9BKNL9O0",
#							"attrs": {
#								"cast": ""
#							}
#						},
#						"role": "Assistant",
#						"channel": "Chat",
#						"text": "#input",
#						"outlet": {
#							"jaxId": "1J9BKNL9O1",
#							"attrs": {
#								"id": "Result",
#								"desc": "输出节点。"
#							},
#							"linkedSeg": "1J9BKNDAF0"
#						}
#					},
#					"icon": "hudtxt.svg"
#				}
#			]
#		},
#		"desc": "这是一个AI代理。",
#		"exportAPI": "true",
#		"exportAddOn": "false",
#		"addOnOpts": ""
#	}
#}