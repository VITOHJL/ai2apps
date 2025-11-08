//Auto genterated by Cody
import pathLib from "path";
import Base64 from "../../agenthub/base64.mjs";
import {trimJSON} from "../../agenthub/ChatSession.mjs";
import {URL} from "url";
/*#{1HDBOSUN90MoreImports*/
import fsp from 'fs/promises';
/*}#1HDBOSUN90MoreImports*/
const agentURL=(new URL(import.meta.url)).pathname;
let basePath=pathLib.dirname(agentURL);
// 修复 Windows 路径问题：处理 file:// URL 转换后的路径格式
if (process.platform === 'win32') {
	// 移除开头的反斜杠（/D:/... -> D:/...）
	if (basePath.startsWith('/') && /^\/[A-Z]:/.test(basePath)) {
		basePath = basePath.substring(1);
	}
	// 规范化路径（统一使用反斜杠）
	basePath = pathLib.normalize(basePath);
}
const VFACT=null;
const argsTemplate={
	properties:{
		"question":{
			"name":"question","type":"string",
			"defaultValue":"",
			"desc":"用户研究的问题",
		}
	},
	/*#{1HDBOSUN90ArgsView*/
	/*}#1HDBOSUN90ArgsView*/
};

/*#{1HDBOSUN90StartDoc*/
/*}#1HDBOSUN90StartDoc*/
//----------------------------------------------------------------------------
let research=async function(session){
	let question;
	const $ln=session.language||"EN";
	let context,globalContext=session.globalContext;
	let self;
	let InitBash,InitConda,FixArgs,Run,Show;
	/*#{1HDBOSUN90LocalVals*/
	let nodeJSON, conda;
	try {
			const agentJsonPath = pathLib.join(basePath, "agent.json");
			// 规范化路径（处理 Windows 路径问题）
			const normalizedPath = pathLib.normalize(agentJsonPath);
			nodeJSON=await fsp.readFile(normalizedPath, "utf8");
			nodeJSON=JSON.parse(nodeJSON);
			nodeJSON.entry=nodeJSON.entry||"../tabos/AgentNodeMain.py";
			conda = nodeJSON.conda;
		}catch(err){
			throw Error(`Can't read/parse ${pathLib.join(basePath, "agent.json")}. Please make sure your agent path and agent.json is correct. Error: ${err.message}`);
		}
	/*}#1HDBOSUN90LocalVals*/
	
	function parseAgentArgs(input){
		if(typeof(input)=='object'){
			question=input.question;
		}else{
			question=undefined;
		}
		/*#{1HDBOSUN90ParseArgs*/
		/*}#1HDBOSUN90ParseArgs*/
	}
	
	/*#{1HDBOSUN90PreContext*/
	/*}#1HDBOSUN90PreContext*/
	context={};
	/*#{1HDBOSUN90PostContext*/
	/*}#1HDBOSUN90PostContext*/
	let $agent,agent,segs={};
	segs["InitBash"]=InitBash=async function(input){//:1ITI8S4IH0
		let result,args={};
		args['bashId']="";
		args['action']="Create";
		args['commands']=undefined;
		args['options']={client:true};
		/*#{1ITI8S4IH0PreCodes*/
		
		
		/*}#1ITI8S4IH0PreCodes*/
		result= await session.pipeChat("/@AgentBuilder/Bash.js",args,false);
		/*#{1ITI8S4IH0PostCodes*/
		globalContext.bash=result;
		/*}#1ITI8S4IH0PostCodes*/
		return {seg:InitConda,result:(result),preSeg:"1ITI8S4IH0",outlet:"1ITI8T8Q60"};
	};
	InitBash.jaxId="1ITI8S4IH0"
	InitBash.url="InitBash@"+agentURL
	
	segs["InitConda"]=InitConda=async function(input){//:1ITI8VPKA0
		let result,args={};
		args['bashId']=globalContext.bash;
		args['action']="Command";
		args['commands']=[`conda activate ${conda}`,`cd "${decodeURIComponent(basePath)}"`];
		args['options']=undefined;
		result= await session.pipeChat("/@AgentBuilder/Bash.js",args,false);
		return {seg:Run,result:(result),preSeg:"1ITI8VPKA0",outlet:"1ITI91C840"};
	};
	InitConda.jaxId="1ITI8VPKA0"
	InitConda.url="InitConda@"+agentURL
	
	segs["FixArgs"]=FixArgs=async function(input){//:1ITI91MQ10
		let result=input;
		let missing=false;
		let smartAsk=false;
		if(question===undefined || question==="") missing=true;
		if(missing){
			result=await session.pipeChat("/@tabos/HubFixArgs.mjs",{"argsTemplate":argsTemplate,"command":input,smartAsk:smartAsk},false);
			parseAgentArgs(result);
		}
		return {seg:InitBash,result:(result),preSeg:"1ITI91MQ10",outlet:"1ITI9242U0"};
	};
	FixArgs.jaxId="1ITI91MQ10"
	FixArgs.url="FixArgs@"+agentURL
	
	segs["Run"]=Run=async function(input){//:1ITI93V1B0
		let result,args={};
		args['bashId']=globalContext.bash;
		args['action']="Command";
		args['commands']=`python run.py --question '${question}'`;
		args['options']=undefined;
		result= await session.pipeChat("/@AgentBuilder/Bash.js",args,false);
		return {seg:Show,result:(result),preSeg:"1ITI93V1B0",outlet:"1ITI9B4560"};
	};
	Run.jaxId="1ITI93V1B0"
	Run.url="Run@"+agentURL
	
	segs["Show"]=Show=async function(input){//:1ITI9EM970
		let result=input;
		let opts={txtHeader:($agent.showName||$agent.name||null)};
		let role="assistant";
		let content=input;
		/*#{1ITI9EM970PreCodes*/
		content=await fsp.readFile("/tmp/result.md","utf-8");
		/*}#1ITI9EM970PreCodes*/
		session.addChatText(role,content,opts);
		/*#{1ITI9EM970PostCodes*/
		result=await session.saveHubTextFile("result.md", content);
		/*}#1ITI9EM970PostCodes*/
		return {result:result};
	};
	Show.jaxId="1ITI9EM970"
	Show.url="Show@"+agentURL
	
	agent=$agent={
		isAIAgent:true,
		session:session,
		name:"research",
		url:agentURL,
		autoStart:true,
		jaxId:"1HDBOSUN90",
		context:context,
		livingSeg:null,
		execChat:async function(input/*{question}*/){
			let result;
			parseAgentArgs(input);
			/*#{1HDBOSUN90PreEntry*/
			/*}#1HDBOSUN90PreEntry*/
			result={seg:FixArgs,"input":input};
			/*#{1HDBOSUN90PostEntry*/
			/*}#1HDBOSUN90PostEntry*/
			return result;
		},
		/*#{1HDBOSUN90MoreAgentAttrs*/
		/*}#1HDBOSUN90MoreAgentAttrs*/
	};
	/*#{1HDBOSUN90PostAgent*/
	/*}#1HDBOSUN90PostAgent*/
	return agent;
};
/*#{1HDBOSUN90ExCodes*/
/*}#1HDBOSUN90ExCodes*/

//#CodyExport>>>
//#CodyExport<<<
/*#{1HDBOSUN90PostDoc*/
/*}#1HDBOSUN90PostDoc*/


export default research;
export{research};
/*Cody Project Doc*/
//{
//	"type": "docfile",
//	"def": "DocAIAgent",
//	"jaxId": "1HDBOSUN90",
//	"attrs": {
//		"editObjs": {
//			"jaxId": "1HDBOSUNA0",
//			"attrs": {
//				"agent": {
//					"type": "objclass",
//					"def": "ObjClass",
//					"jaxId": "1HDBOSUNA4",
//					"attrs": {
//						"constructArgs": {
//							"jaxId": "1HDBOSUNB0",
//							"attrs": {}
//						},
//						"superClass": "",
//						"properties": {
//							"jaxId": "1HDBOSUNB1",
//							"attrs": {}
//						},
//						"functions": {
//							"jaxId": "1HDBOSUNB2",
//							"attrs": {}
//						},
//						"mockupOnly": "false",
//						"nullMockup": "false",
//						"exportType": "UI Data Template",
//						"exportClass": "false"
//					},
//					"mockups": {}
//				}
//			}
//		},
//		"agent": {
//			"jaxId": "1HDBOSUNA1",
//			"attrs": {}
//		},
//		"showName": "",
//		"entry": "FixArgs",
//		"autoStart": "true",
//		"inBrowser": "false",
//		"debug": "true",
//		"apiArgs": {
//			"jaxId": "1ITI8TS3T0",
//			"attrs": {
//				"question": {
//					"type": "object",
//					"def": "AgentCallArgument",
//					"jaxId": "1ITI93BP80",
//					"attrs": {
//						"type": "String",
//						"mockup": "\"\"",
//						"desc": "用户研究的问题"
//					}
//				}
//			}
//		},
//		"localVars": {
//			"jaxId": "1HDBOSUNA2",
//			"attrs": {}
//		},
//		"context": {
//			"jaxId": "1HDBOSUNA3",
//			"attrs": {}
//		},
//		"globalMockup": {
//			"jaxId": "1HDIJB7SK6",
//			"attrs": {}
//		},
//		"segs": {
//			"attrs": [
//				{
//					"type": "aiseg",
//					"def": "Bash",
//					"jaxId": "1ITI8S4IH0",
//					"attrs": {
//						"id": "InitBash",
//						"viewName": "",
//						"label": "",
//						"x": "200",
//						"y": "100",
//						"desc": "这是一个AISeg。",
//						"codes": "true",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1ITI8TS3T1",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1ITI8TS3T2",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"bashId": "\"\"",
//						"action": "Create",
//						"commands": "",
//						"options": "#{client:true}",
//						"outlet": {
//							"jaxId": "1ITI8T8Q60",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1ITI8VPKA0"
//						}
//					},
//					"icon": "terminal.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "Bash",
//					"jaxId": "1ITI8VPKA0",
//					"attrs": {
//						"id": "InitConda",
//						"viewName": "",
//						"label": "",
//						"x": "415",
//						"y": "100",
//						"desc": "这是一个AISeg。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1ITI91C8A0",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1ITI91C8A1",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"bashId": "#globalContext.bash",
//						"action": "Command",
//						"commands": "#[`conda activate ${conda}`,`cd \"${decodeURIComponent(basePath)}\"`]",
//						"options": "",
//						"outlet": {
//							"jaxId": "1ITI91C840",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1ITI93V1B0"
//						}
//					},
//					"icon": "terminal.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "fixArgs",
//					"jaxId": "1ITI91MQ10",
//					"attrs": {
//						"id": "FixArgs",
//						"viewName": "",
//						"label": "",
//						"x": "-60",
//						"y": "100",
//						"desc": "这是一个AISeg。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"smartAsk": "false",
//						"outlet": {
//							"jaxId": "1ITI9242U0",
//							"attrs": {
//								"id": "Next",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1ITI8S4IH0"
//						}
//					},
//					"icon": "args.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "Bash",
//					"jaxId": "1ITI93V1B0",
//					"attrs": {
//						"id": "Run",
//						"viewName": "",
//						"label": "",
//						"x": "625",
//						"y": "100",
//						"desc": "这是一个AISeg。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1ITI9B45C0",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1ITI9B45C1",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"bashId": "#globalContext.bash",
//						"action": "Command",
//						"commands": "#`python run.py --question '${question}'`",
//						"options": "",
//						"outlet": {
//							"jaxId": "1ITI9B4560",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1ITI9EM970"
//						}
//					},
//					"icon": "terminal.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "output",
//					"jaxId": "1ITI9EM970",
//					"attrs": {
//						"id": "Show",
//						"viewName": "",
//						"label": "",
//						"x": "805",
//						"y": "100",
//						"desc": "这是一个AISeg。",
//						"codes": "true",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1ITI9HPTT0",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1ITI9HPTT1",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"role": "Assistant",
//						"text": "#input",
//						"outlet": {
//							"jaxId": "1ITI9ER9J0",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							}
//						}
//					},
//					"icon": "hudtxt.svg"
//				}
//			]
//		},
//		"desc": "这是一个AI代理。",
//		"exportAPI": "false",
//		"exportAddOn": "false",
//		"addOnOpts": ""
//	}
//}