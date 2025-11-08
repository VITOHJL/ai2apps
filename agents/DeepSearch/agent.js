//Auto genterated by Cody
import pathLib from "path";
import Base64 from "../../agenthub/base64.mjs";
import {trimJSON} from "../../agenthub/ChatSession.mjs";
import {URL} from "url";
/*#{1HDBOSUN90MoreImports*/
/*}#1HDBOSUN90MoreImports*/
const agentURL=(new URL(import.meta.url)).pathname;
const basePath=pathLib.dirname(agentURL);
const VFACT=null;
const argsTemplate={
	properties:{
		"question":{
			"name":"question","type":"string",
			"required":true,
			"defaultValue":"",
			"desc":"用户的完整需求",
		}
	},
	/*#{1HDBOSUN90ArgsView*/
	/*}#1HDBOSUN90ArgsView*/
};

/*#{1HDBOSUN90StartDoc*/
/**
	* 步骤 1：搜索获得文章链接
	*/
async function fetchLinks(customQuery, maxResults = 5) {
		const options = {
				method: "POST",
				headers: {
						Authorization: "Bearer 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",
						"Content-Type": "application/json"
				},
				body: JSON.stringify({
						query: customQuery,
						max_results: maxResults,
						topic: "general",
						search_depth: "basic",
						include_answer: false,
						include_raw_content: false
				})
		};

		const response = await fetch("https://api.tavily.com/search", options);
		const { results = [] } = await response.json();

		return results
				.filter(r => r.url)
				.map(r => r.url);
}

/**
	* 步骤 2：调用提取接口，把结果格式化成指定字符串
	*/
async function extractArticle(url) {
		try {
				const resp = await fetch("http://8.140.204.249:8000/extract_from_url", {
						method: "POST",
						headers: { "Content-Type": "application/json" },
						body: JSON.stringify({ url })
				});

				const data = await resp.json();

				if (data.success) {
						// 提取成功
						return `文章链接：${url}\n文章内容：${data.text}`;
				} else {
						// 提取失败
						return `文章链接：${url}\n文章内容：提取失败`;
				}
		} catch (err) {
				console.error("提取请求出错：", err);
				return `文章链接：${url}\n文章内容：请求失败`;
		}
}

/**
	* 步骤 3：组合使用——搜索 + 正文提取
	*/
async function fetchLinksAndArticles(customQuery, maxResults = 5) {
		const links = await fetchLinks(customQuery, maxResults);

		// 并发提取正文
		const articleStrings = await Promise.all(
				links.map(link => extractArticle(link))
		);

		// 如需一个大字符串，可返回 articleStrings.join("\n---\n");
		return articleStrings.join("\n---\n");
}

// 示例调用
// (async () => {
//   const res = await fetchLinksAndArticles("openai news", 3);
//   console.log(res.join("\n---\n"));
// })();


/*}#1HDBOSUN90StartDoc*/
//----------------------------------------------------------------------------
let agent=async function(session){
	let question;
	const $ln=session.language||"EN";
	let context,globalContext=session.globalContext;
	let self;
	let LLM,Loop,output,Final,final_output,FixArgs,Save,Search;
	/*#{1HDBOSUN90LocalVals*/
	let all_content = "", questions;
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
	segs["LLM"]=LLM=async function(input){//:1IMP46Q3I0
		let prompt;
		let result;
		
		let opts={
			platform:"Claude",
			mode:"claude-3-7-sonnet-latest",
			maxToken:2000,
			temperature:0,
			topP:1,
			fqcP:0,
			prcP:0,
			secret:false,
			responseFormat:"json_object"
		};
		let chatMem=LLM.messages
		let seed="";
		if(seed!==undefined){opts.seed=seed;}
		let messages=[
			{role:"system",content:`当前是${Date().toString()}。你现在是一位搜索策略专家。当我描述一个事件或主题时，请你按照以下要求返回结果：

1. 分析该事件或主题，识别出与之相关的重要方面，如背景、关键人物、关键事件、影响等（建议4-5个）。
2. 针对每个方面，请提供1个详细的搜索短语。每个搜索短语应包含足够的描述信息，确保查询内容明确指向该事件或主题的具体情况，避免歧义。
3. 返回结果必须是有效的 JSON 格式，并且只包含两个顶级键："event" 和 "analysis"，其中：
   - "event" 的值为事件或主题的名称（字符串）。
   - "analysis" 的值为一个对象，每个键代表一个方面，对应的值为一个字符串，为详细的搜索短语。

请严格遵守以上要求，并仅返回符合要求的 JSON 格式内容。
`},
		];
		prompt=input;
		if(prompt!==null){
			if(typeof(prompt)!=="string"){
				prompt=JSON.stringify(prompt,null,"	");
			}
			let msg={role:"user",content:prompt};messages.push(msg);
		}
		result=await session.callSegLLM("LLM@"+agentURL,opts,messages,true);
		result=trimJSON(result);
		return {seg:Loop,result:(result),preSeg:"1IMP46Q3I0",outlet:"1IMP485FN0"};
	};
	LLM.jaxId="1IMP46Q3I0"
	LLM.url="LLM@"+agentURL
	
	segs["Loop"]=Loop=async function(input){//:1IMP52QHA0
		let result=input;
		let list=Object.values(input.analysis);
		let i,n,item,loopR;
		n=list.length;
		for(i=0;i<n;i++){
			item=list[i];
			loopR=await session.runAISeg(agent,output,item,"1IMP52QHA0","1IMP56A840")
			if(loopR==="break"){
				break;
			}
		}
		return {seg:Final,result:(result),preSeg:"1IMP52QHA0",outlet:"1IMP56A850"};
	};
	Loop.jaxId="1IMP52QHA0"
	Loop.url="Loop@"+agentURL
	
	segs["output"]=output=async function(input){//:1IMP5684K0
		let result=input;
		let opts={txtHeader:($agent.showName||$agent.name||null)};
		let role="assistant";
		let content="正在分析 " + input + "...";
		session.addChatText(role,content,opts);
		return {seg:Search,result:(result),preSeg:"1IMP5684K0",outlet:"1IMP56A851"};
	};
	output.jaxId="1IMP5684K0"
	output.url="output@"+agentURL
	
	segs["Final"]=Final=async function(input){//:1IMP90MF10
		let prompt;
		let result;
		
		let opts={
			platform:"Claude",
			mode:"claude-3-7-sonnet-latest",
			maxToken:32768,
			temperature:0,
			topP:1,
			fqcP:0,
			prcP:0,
			secret:false,
			responseFormat:"text"
		};
		let chatMem=Final.messages
		let seed="";
		if(seed!==undefined){opts.seed=seed;}
		let messages=[
			{role:"system",content:"You are a smart assistant."},
		];
		prompt=`你是一位领域研究员。请根据 **研究问题** 与 **检索资料**，撰写一份结构清晰、信息密集的 Markdown 报告。

---
### 研究问题
${questions}

### 检索资料
${all_content.slice(0, 127000)}
---

## 输出要求
1. **标题**  
   - 用一句话概括研究主题，作为一级标题 \`#\`。

2. **分条总结**  
   - 以 \`##\` 引出多个核心主题（按逻辑或重要性排序）。  
   - 主题示例：概念定义，现状概览、技术突破、案例分析、挑战与空白、未来趋势等。  
   - 在每个主题下，用无序列表 \`*\` 给出 5–8 条关键信息；可在必要处插入子列表或行内粗体/斜体强调。  
   - 每条信息 1–3 句，既提供事实数据，又给出简要分析或洞见。

3. **篇幅**  
   - **总字数 ≥ 2000 字**。  

4. **引用**    
   - 文末 \`### 参考资料\` 列出完整来源：作者（如果有）/ 标题 / 链接。

5. **语气与格式**  
   - 保持客观、精炼、逻辑清晰；避免与研究无关的闲谈。  
   - 使用 Markdown 标题、列表、行内标记等，确保易读。

---

### 结构示例

# XXX 方向的关键洞见

## 现状概览
* 全球市场规模已达 …，同比增长 … % [(1)]  
* 主流应用场景包括 …，其中 … 占比 … % [(2)]  
* …

## 技术突破
* **创新算法 A** 显著提升了 …；实验显示 … [(3)]  
* …

## 挑战与空白
* 数据隐私仍是核心障碍 … [(4)]  
* …

## 未来趋势
* 行业预计在 20XX 年达到 … [(5)]  
* …

### 参考资料
1. 作者. 标题. 年份. 来源
2. ...
`;
		if(prompt!==null){
			if(typeof(prompt)!=="string"){
				prompt=JSON.stringify(prompt,null,"	");
			}
			let msg={role:"user",content:prompt};messages.push(msg);
		}
		result=await session.callSegLLM("Final@"+agentURL,opts,messages,true);
		return {seg:final_output,result:(result),preSeg:"1IMP90MF10",outlet:"1IMP93B7A0"};
	};
	Final.jaxId="1IMP90MF10"
	Final.url="Final@"+agentURL
	
	segs["final_output"]=final_output=async function(input){//:1IMP94H8V0
		let result=input;
		let opts={txtHeader:($agent.showName||$agent.name||null)};
		let role="assistant";
		let content=input;
		session.addChatText(role,content,opts);
		return {seg:Save,result:(result),preSeg:"1IMP94H8V0",outlet:"1IMP94NRV0"};
	};
	final_output.jaxId="1IMP94H8V0"
	final_output.url="final_output@"+agentURL
	
	segs["FixArgs"]=FixArgs=async function(input){//:1IMPAHB210
		let result=input;
		let missing=false;
		let smartAsk=false;
		/*#{1IMPAHB210PreCodes*/
		/*}#1IMPAHB210PreCodes*/
		if(question===undefined || question==="") missing=true;
		if(missing){
			result=await session.pipeChat("/@tabos/HubFixArgs.mjs",{"argsTemplate":argsTemplate,"command":input,smartAsk:smartAsk},false);
			parseAgentArgs(result);
		}
		/*#{1IMPAHB210PostCodes*/
		questions=question;
		/*}#1IMPAHB210PostCodes*/
		return {seg:LLM,result:(result),preSeg:"1IMPAHB210",outlet:"1IMPAJ16V0"};
	};
	FixArgs.jaxId="1IMPAHB210"
	FixArgs.url="FixArgs@"+agentURL
	
	segs["Save"]=Save=async function(input){//:1ISV89PPL0
		let result,args={};
		args['nodeName']="AgentBuilder";
		args['callAgent']="ToolWriteFile.js";
		args['callArg']={content:input,filePath:"/tmp/result.md",append:false};
		args['checkUpdate']=true;
		args['options']="";
		result= await session.pipeChat("/@tabos/RemoteChat.mjs",args,false);
		return {result:result};
	};
	Save.jaxId="1ISV89PPL0"
	Save.url="Save@"+agentURL
	
	segs["Search"]=Search=async function(input){//:1ISVEC3SN0
		let result=input
		/*#{1ISVEC3SN0Code*/
		result=await fetchLinksAndArticles(input);
		all_content += result + "\n";
		/*}#1ISVEC3SN0Code*/
		return {result:result};
	};
	Search.jaxId="1ISVEC3SN0"
	Search.url="Search@"+agentURL
	
	agent=$agent={
		isAIAgent:true,
		session:session,
		name:"agent",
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


export default agent;
export{agent};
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
//			"jaxId": "1IMP485FP0",
//			"attrs": {
//				"question": {
//					"type": "object",
//					"def": "AgentCallArgument",
//					"jaxId": "1IMPAJ1770",
//					"attrs": {
//						"type": "String",
//						"mockup": "\"\"",
//						"desc": "用户的完整需求",
//						"required": "true"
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
//					"def": "callLLM",
//					"jaxId": "1IMP46Q3I0",
//					"attrs": {
//						"id": "LLM",
//						"viewName": "",
//						"label": "",
//						"x": "285",
//						"y": "100",
//						"desc": "执行一次LLM调用。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1IMP485FP1",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1IMP485FP2",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"platform": "Claude",
//						"mode": "claude-3-7-sonnet-latest",
//						"system": "#`当前是${Date().toString()}。你现在是一位搜索策略专家。当我描述一个事件或主题时，请你按照以下要求返回结果：\n\n1. 分析该事件或主题，识别出与之相关的重要方面，如背景、关键人物、关键事件、影响等（建议4-5个）。\n2. 针对每个方面，请提供1个详细的搜索短语。每个搜索短语应包含足够的描述信息，确保查询内容明确指向该事件或主题的具体情况，避免歧义。\n3. 返回结果必须是有效的 JSON 格式，并且只包含两个顶级键：\"event\" 和 \"analysis\"，其中：\n   - \"event\" 的值为事件或主题的名称（字符串）。\n   - \"analysis\" 的值为一个对象，每个键代表一个方面，对应的值为一个字符串，为详细的搜索短语。\n\n请严格遵守以上要求，并仅返回符合要求的 JSON 格式内容。\n`",
//						"temperature": "0",
//						"maxToken": "2000",
//						"topP": "1",
//						"fqcP": "0",
//						"prcP": "0",
//						"messages": {
//							"attrs": []
//						},
//						"prompt": "#input",
//						"seed": "",
//						"outlet": {
//							"jaxId": "1IMP485FN0",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1IMP52QHA0"
//						},
//						"secret": "false",
//						"allowCheat": "false",
//						"GPTCheats": {
//							"attrs": []
//						},
//						"shareChatName": "",
//						"keepChat": "No",
//						"clearChat": "2",
//						"apiFiles": {
//							"attrs": []
//						},
//						"parallelFunction": "false",
//						"responseFormat": "json_object",
//						"formatDef": "\"\""
//					},
//					"icon": "llm.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "loopArray",
//					"jaxId": "1IMP52QHA0",
//					"attrs": {
//						"id": "Loop",
//						"viewName": "",
//						"label": "",
//						"x": "490",
//						"y": "100",
//						"desc": "这是一个AISeg。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1IMP56A8D0",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1IMP56A8D1",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"loopArray": "#Object.values(input.analysis)",
//						"method": "forEach",
//						"outlet": {
//							"jaxId": "1IMP56A840",
//							"attrs": {
//								"id": "Looper",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1IMP5684K0"
//						},
//						"catchlet": {
//							"jaxId": "1IMP56A850",
//							"attrs": {
//								"id": "Next",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1IMP90MF10"
//						}
//					},
//					"icon": "loop_array.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "output",
//					"jaxId": "1IMP5684K0",
//					"attrs": {
//						"id": "output",
//						"viewName": "",
//						"label": "",
//						"x": "670",
//						"y": "85",
//						"desc": "这是一个AISeg。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1IMP56A8D2",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1IMP56A8D3",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"role": "Assistant",
//						"text": "#\"正在分析 \" + input + \"...\"",
//						"outlet": {
//							"jaxId": "1IMP56A851",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1ISVEC3SN0"
//						}
//					},
//					"icon": "hudtxt.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "callLLM",
//					"jaxId": "1IMP90MF10",
//					"attrs": {
//						"id": "Final",
//						"viewName": "",
//						"label": "",
//						"x": "670",
//						"y": "195",
//						"desc": "执行一次LLM调用。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1IMP93B7L0",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1IMP93B7L1",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"platform": "Claude",
//						"mode": "claude-3-7-sonnet-latest",
//						"system": "You are a smart assistant.",
//						"temperature": "0",
//						"maxToken": "32768",
//						"topP": "1",
//						"fqcP": "0",
//						"prcP": "0",
//						"messages": {
//							"attrs": []
//						},
//						"prompt": "#`你是一位领域研究员。请根据 **研究问题** 与 **检索资料**，撰写一份结构清晰、信息密集的 Markdown 报告。\n\n---\n### 研究问题\n${questions}\n\n### 检索资料\n${all_content.slice(0, 127000)}\n---\n\n## 输出要求\n1. **标题**  \n   - 用一句话概括研究主题，作为一级标题 \\`#\\`。\n\n2. **分条总结**  \n   - 以 \\`##\\` 引出多个核心主题（按逻辑或重要性排序）。  \n   - 主题示例：概念定义，现状概览、技术突破、案例分析、挑战与空白、未来趋势等。  \n   - 在每个主题下，用无序列表 \\`*\\` 给出 5–8 条关键信息；可在必要处插入子列表或行内粗体/斜体强调。  \n   - 每条信息 1–3 句，既提供事实数据，又给出简要分析或洞见。\n\n3. **篇幅**  \n   - **总字数 ≥ 2000 字**。  \n\n4. **引用**    \n   - 文末 \\`### 参考资料\\` 列出完整来源：作者（如果有）/ 标题 / 链接。\n\n5. **语气与格式**  \n   - 保持客观、精炼、逻辑清晰；避免与研究无关的闲谈。  \n   - 使用 Markdown 标题、列表、行内标记等，确保易读。\n\n---\n\n### 结构示例\n\n# XXX 方向的关键洞见\n\n## 现状概览\n* 全球市场规模已达 …，同比增长 … % [(1)]  \n* 主流应用场景包括 …，其中 … 占比 … % [(2)]  \n* …\n\n## 技术突破\n* **创新算法 A** 显著提升了 …；实验显示 … [(3)]  \n* …\n\n## 挑战与空白\n* 数据隐私仍是核心障碍 … [(4)]  \n* …\n\n## 未来趋势\n* 行业预计在 20XX 年达到 … [(5)]  \n* …\n\n### 参考资料\n1. 作者. 标题. 年份. 来源\n2. ...\n`",
//						"seed": "",
//						"outlet": {
//							"jaxId": "1IMP93B7A0",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1IMP94H8V0"
//						},
//						"secret": "false",
//						"allowCheat": "false",
//						"GPTCheats": {
//							"attrs": []
//						},
//						"shareChatName": "",
//						"keepChat": "No",
//						"clearChat": "2",
//						"apiFiles": {
//							"attrs": []
//						},
//						"parallelFunction": "false",
//						"responseFormat": "text",
//						"formatDef": "\"\""
//					},
//					"icon": "llm.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "output",
//					"jaxId": "1IMP94H8V0",
//					"attrs": {
//						"id": "final_output",
//						"viewName": "",
//						"label": "",
//						"x": "850",
//						"y": "195",
//						"desc": "这是一个AISeg。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1IMP94NS50",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1IMP94NS51",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"role": "Assistant",
//						"text": "#input",
//						"outlet": {
//							"jaxId": "1IMP94NRV0",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1ISV89PPL0"
//						}
//					},
//					"icon": "hudtxt.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "fixArgs",
//					"jaxId": "1IMPAHB210",
//					"attrs": {
//						"id": "FixArgs",
//						"viewName": "",
//						"label": "",
//						"x": "55",
//						"y": "100",
//						"desc": "这是一个AISeg。",
//						"codes": "true",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"smartAsk": "false",
//						"outlet": {
//							"jaxId": "1IMPAJ16V0",
//							"attrs": {
//								"id": "Next",
//								"desc": "输出节点。"
//							},
//							"linkedSeg": "1IMP46Q3I0"
//						}
//					},
//					"icon": "args.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "RemoteChat",
//					"jaxId": "1ISV89PPL0",
//					"attrs": {
//						"id": "Save",
//						"viewName": "",
//						"label": "",
//						"x": "1070",
//						"y": "195",
//						"desc": "这是一个AISeg。",
//						"codes": "false",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1ISV8BNC90",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1ISV8BNC91",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"nodeName": "AgentBuilder",
//						"callAgent": "ToolWriteFile.js",
//						"callArg": "#{content:input,filePath:\"/tmp/result.md\",append:false}",
//						"checkUpdate": "true",
//						"options": "\"\"",
//						"outlet": {
//							"jaxId": "1ISV8BNC00",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							}
//						}
//					},
//					"icon": "cloudact.svg"
//				},
//				{
//					"type": "aiseg",
//					"def": "code",
//					"jaxId": "1ISVEC3SN0",
//					"attrs": {
//						"id": "Search",
//						"viewName": "",
//						"label": "",
//						"x": "880",
//						"y": "85",
//						"desc": "这是一个AISeg。",
//						"mkpInput": "$$input$$",
//						"segMark": "None",
//						"context": {
//							"jaxId": "1ISVED8RL0",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"global": {
//							"jaxId": "1ISVED8RL1",
//							"attrs": {
//								"cast": ""
//							}
//						},
//						"outlet": {
//							"jaxId": "1ISVECK0Q0",
//							"attrs": {
//								"id": "Result",
//								"desc": "输出节点。"
//							}
//						},
//						"outlets": {
//							"attrs": []
//						},
//						"result": "#input"
//					},
//					"icon": "tab_css.svg"
//				}
//			]
//		},
//		"desc": "这是一个AI代理。",
//		"exportAPI": "false",
//		"exportAddOn": "false",
//		"addOnOpts": ""
//	}
//}