import pathLib from "path";

//----------------------------------------------------------------------------
//Exmaple of deploy/install steps:
function install(env,project){
	let $ln=env.$ln||"EN";
	let steps;
	let dirPath,gitPath,gitURL;
	dirPath=project.dirPath;
	gitPath=pathLib.join(dirPath,"prj");
	gitURL=project.gitURL;
	steps=[{"action":"conda","conda":"deep-research","pythonVersion":"3.11"},{"action":"bash", "commands":["pip install requests json-repair openai trafilatura loguru python-dotenv httpx[socks] -i https://pypi.tuna.tsinghua.edu.cn/simple"]}]
	return steps;
}

//----------------------------------------------------------------------------
function uninstall(env,project){
	let $ln=env.$ln||"EN";
	let steps;
	let dirPath,gitPath,gitURL;
	dirPath=project.dirPath;
	gitPath=pathLib.join(dirPath,"prj");
	gitURL=project.gitURL;
	if(env.platform==="darwin" && env.arch==="arm64"){
		steps=[];
	}
	return steps;
};

export default install;
export {install,uninstall}