from concurrent.futures import ThreadPoolExecutor,as_completed
import socket
COMMON_PORTS={21:"FTP",22:"SSH",23:"Telnet",25:"SMTP",53:"DNS",80:"HTTP",110:"POP3",143:"IMAP",443:"HTTPS",445:"SMB",465:"SMTPS",587:"SMTP submission",993:"IMAPS",995:"POP3S",1433:"MSSQL",1521:"Oracle",3306:"MySQL",3389:"RDP",5432:"PostgreSQL",5900:"VNC",6379:"Redis",8000:"HTTP alternate",8080:"HTTP proxy",8443:"HTTPS alternate",9200:"Elasticsearch",27017:"MongoDB"}
def _check(host,port,timeout):
    try:
        with socket.create_connection((host,port),timeout=timeout): return {"port":port,"state":"open","service":COMMON_PORTS.get(port,"unknown")}
    except (OSError,socket.timeout): return None
def scan_common_ports(host,timeout=3,workers=6,ports=None,progress_callback=None):
    selected=[p for p in (ports or list(COMMON_PORTS)) if isinstance(p,int) and 1<=p<=65535][:100]; found=[]; done=0; total=len(selected)
    with ThreadPoolExecutor(max_workers=max(1,min(workers,12))) as pool:
        futures={pool.submit(_check,host,p,timeout):p for p in selected}
        for future in as_completed(futures):
            item=future.result(); done+=1
            if item: found.append(item)
            if progress_callback: progress_callback(done,total,futures[future],item)
    return sorted(found,key=lambda x:x["port"])
