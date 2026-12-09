interface Attack {
    time:string;
    ip:string;
    location:string;
    username:string;
    password:string;
}
const head=document.getElementById('head') as HTMLDivElement;
const board=document.getElementById('board') as HTMLDivElement;

async function load(): Promise<void>{
    try{
        const res = await fetch(`../../logs/attacks.json?t=${Date.now()}`);
        const text:string=await res.text();
        const lines:string[]=text.trim().split('\n').filter(i => i).reverse();

        head.innerText=`total attacks logged:${lines.length} | Auto-refresh:2s | Listening:0.0.0.0:2222`;
        
        let dash=''
        lines.slice(0,50).forEach((line:string)=>{
            try{
                const jdata:Attack=JSON.parse(line);
                dash +=`
                <div class="log-entry">
                 <span class="ip">[${jdata.time}] ${jdata.ip}</span>
                 <span class="loc">location :(${jdata.location})</span>
                 <span class="cred">username :${jdata.username}| password:${jdata.password}</span>
                </div>
                `
            }catch{
                //board.textContent= "EEEEERRRRRROOOOORRRRRR"
            }
        });
        board.innerHTML=dash || `No attack`
    }catch(err){
        board.innerHTML='logs/attack.json not found'
    }
}
load();
setInterval(load,2000);




