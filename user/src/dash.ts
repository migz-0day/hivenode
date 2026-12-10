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
                <tr class="log-entry">
                 <td class="ip">[${jdata.time}]</td><td class="ip"> ${jdata.ip}</td>
                 <td class="loc"> :(${jdata.location})</td>
                 <td class="cred"> :${jdata.username} | ${jdata.password}</td>
                </tr>
                `//span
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