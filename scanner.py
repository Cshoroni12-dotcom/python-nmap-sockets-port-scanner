import nmap
nm = nmap.PortScanner()
target = "45.33.32.156" #scanes the nmap .org(perm)
options = "-sV -sC scan_results"
nm.scan(target, arguments=options)
for host in nm.all_hosts(): #outerloop going to iterate to hosts that have been returned
    print("Host : %s (%s)" % (host, nm[host].hostname()))
    print("State : %s" % nm[host].state())
    for protocol in nm[host].all_protocols(): #this is innerloop and will iterate everything that have been used by the host
        print("Protocol : %s" % protocol)
        port_info = nm[host][protocol]
        for port, state in port_info.items(): #inner most loop iterate through the lists  of ports and iterate their states = why there is itams()
            print("Port : %s\tState : %s" % (port, state['state']))
#took a month to understand