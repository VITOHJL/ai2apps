//Auto genterated by Cody
import {$P,VFACT,callAfter,sleep} from "/@vfact";
import pathLib from "/@path";
import inherits from "/@inherits";
import Base64 from "/@tabos/utils/base64.js";
import {trimJSON} from "/@aichat/utils.js";
/*#{1ITIBIB300MoreImports*/
/*}#1ITIBIB300MoreImports*/
const agentURL=(new URL(import.meta.url)).pathname;
const basePath=pathLib.dirname(agentURL);
const $ln=VFACT.lanCode||"EN";
/*#{1ITIBIB300StartDoc*/
/*}#1ITIBIB300StartDoc*/
//----------------------------------------------------------------------------
let DeepResearch=async function(session){
	let execInput;
	const $ln=session.language||"EN";
	let context,globalContext=session.globalContext;
	let self;
	let Run;
	/*#{1ITIBIB300LocalVals*/
	/*}#1ITIBIB300LocalVals*/
	
	function parseAgentArgs(input){
		execInput=input;
		/*#{1ITIBIB300ParseArgs*/
		/*}#1ITIBIB300ParseArgs*/
	}
	
	/*#{1ITIBIB300PreContext*/
	/*}#1ITIBIB300PreContext*/
	context={};
	context=VFACT.flexState(context);
	/*#{1ITIBIB300PostContext*/
	/*}#1ITIBIB300PostContext*/
	let $agent,agent,segs={};
	segs["Run"]=Run=async function(input){//:1ITIBIEOV0
		let result,args={};
		args['nodeName']="DeepResearch";
		args['callAgent']="research.js";
		args['callArg']=input;
		args['checkUpdate']=true;
		args['options']="";
		result= await session.pipeChat("/@aichat/ai/RemoteChat.js",args,false);
		return {result:result};
	};
	Run.jaxId="1ITIBIEOV0"
	Run.url="Run@"+agentURL
	
	agent=$agent={
		isAIAgent:true,
		session:session,
		name:"DeepResearch",
		url:agentURL,
		autoStart:true,
		jaxId:"1ITIBIB300",
		context:context,
		livingSeg:null,
		execChat:async function(input){
			let result;
			parseAgentArgs(input);
			/*#{1ITIBIB300PreEntry*/
			/*}#1ITIBIB300PreEntry*/
			result={seg:Run,"input":input};
			/*#{1ITIBIB300PostEntry*/
			/*}#1ITIBIB300PostEntry*/
			return result;
		},
		/*#{1ITIBIB300MoreAgentAttrs*/
		/*}#1ITIBIB300MoreAgentAttrs*/
	};
	/*#{1ITIBIB300PostAgent*/
	/*}#1ITIBIB300PostAgent*/
	return agent;
};
/*#{1ITIBIB300ExCodes*/
/*}#1ITIBIB300ExCodes*/

//#CodyExport>>>
export const ChatAPI=[{
	def:{
		name: "DeepResearch",
		description: "浏览器深度检索与智能摘要/报告生成器。当用户需要获取具体信息并进一步分析，或者需要编写某个主题的报告时，调用此工具。它会对指定数据源或互联网执行递归式搜索、聚合并输出结构化结果或完整报告。",
		parameters:{
			type: "object",
			properties:{
			}
		}
	},
	agent: DeepResearch
}];

//:Export Edit-AddOn:
const DocAIAgentExporter=VFACT?VFACT.classRegs.DocAIAgentExporter:null;
if(DocAIAgentExporter){
	const EditAttr=VFACT.classRegs.EditAttr;
	const EditAISeg=VFACT.classRegs.EditAISeg;
	const EditAISegOutlet=VFACT.classRegs.EditAISegOutlet;
	const SegObjShellAttr=EditAISeg.SegObjShellAttr;
	const SegOutletDef=EditAISegOutlet.SegOutletDef;
	const docAIAgentExporter=DocAIAgentExporter.prototype;
	const packExtraCodes=docAIAgentExporter.packExtraCodes;
	const packResult=docAIAgentExporter.packResult;
	const varNameRegex = /^[a-zA-Z_$][a-zA-Z0-9_$]*$/;
	
	EditAISeg.regDef({
		name:"DeepResearch",showName:"DeepResearch",icon:"agent.svg",catalog:["AI Call"],
		attrs:{
			...SegObjShellAttr,
			"outlet":{name:"outlet",type:"aioutlet",def:SegOutletDef,key:1,fixed:1,edit:false,navi:"doc"}
		},
		listHint:["id","codes","desc"],
		desc:"浏览器深度检索与智能摘要/报告生成器。当用户需要获取具体信息并进一步分析，或者需要编写某个主题的报告时，调用此工具。它会对指定数据源或互联网执行递归式搜索、聚合并输出结构化结果或完整报告。"
	});
	
	DocAIAgentExporter.segTypeExporters["DeepResearch"]=
	function(seg){
		let coder=this.coder;
		let segName=seg.idVal.val;
		let exportDebug=this.isExportDebug();
		segName=(segName &&varNameRegex.test(segName))?segName:("SEG"+seg.jaxId);
		coder.packText(`segs["${segName}"]=${segName}=async function(input){//:${seg.jaxId}`);
		coder.indentMore();coder.newLine();
		{
			coder.packText(`let result,args={};`);coder.newLine();
			this.packExtraCodes(coder,seg,"PreCodes");
			coder.packText(`result= await session.pipeChat("/~/DeepResearch/ai/DeepResearch.js",args,false);`);coder.newLine();
			this.packExtraCodes(coder,seg,"PostCodes");
			this.packUpdateContext(coder,seg);
			this.packUpdateGlobal(coder,seg);
			this.packResult(coder,seg,seg.outlet);
		}
		coder.indentLess();coder.maybeNewLine();
		coder.packText(`};`);coder.newLine();
		if(exportDebug){
			coder.packText(`${segName}.jaxId="${seg.jaxId}"`);coder.newLine();
		}
		coder.packText(`${segName}.url="${segName}@"+agentURL`);coder.newLine();
		coder.newLine();
	};
}
//#CodyExport<<<
/*#{1ITIBIB300PostDoc*/
/*}#1ITIBIB300PostDoc*/


export default DeepResearch;
export{DeepResearch};
/*Cody Project Doc*/
//{
//	"type": "docfile",
//	"def": "DocAIAgent",
//	"jaxId": "1ITIBIB300",
//	"attrs": {
//		"editObjs": {
//			"jaxId": "1ITIBJ3SA0",
//			"attrs": {}
//		},
//		"agent": {
//			"jaxId": "1ITIBJ3SB0",
//			"attrs": {}
//		},
//		"showName": "",
//		"entry": "",
//		"autoStart": "true",
//		"inBrowser": "true",
//		"debug": "true",
//		"apiArgs": {
//			"jaxId": "1ITIBJ3SB1",
//			"attrs": {}
//		},
//		"localVars": {
//			"jaxId": "1ITIBJ3SB2",
//			"attrs": {}
//		},
//		"context": {
//			"jaxId": "1ITIBJ3SB3",
//			"attrs": {}
//		},
//		"globalMockup": {
//			"jaxId": "1ITIBJ3SB4",
//			"attrs": {}
//		},
//		"segs": {
//			"attrs": [
//				{
//					"type": "aiseg",
//					"def": "RemoteChat",
//					"jaxId": "1ITIBIEOV0",
//					"attrs": {
//						"id": "Run",
//						"viewName": "",
//						"label": "",
//						"x": "370",
//						"y": "200",
//						"desc": "这是一个AISeg。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1ITIBJ3SB5",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1ITIBJ3SB6",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"nodeName": "DeepResearch",
//						"callAgent": "research.js",
//						"callArg": "#input",
//						"checkUpdate": "true",
//						"options": "\"\"",
//						"outlet": {
//							"jaxId": "1ITIBJ3S90",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							}
//						}
//					},
//					"icon": "cloudact.svg"
//				}
//			]
//		},
//		"desc": "浏览器深度检索与智能摘要/报告生成器。当用户需要获取具体信息并进一步分析，或者需要编写某个主题的报告时，调用此工具。它会对指定数据源或互联网执行递归式搜索、聚合并输出结构化结果或完整报告。",
//		"exportAPI": "true",
//		"exportAddOn": "true",
//		"addOnOpts": ""
//	}
//}