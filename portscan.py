import socket 
def port_scan(ip,port):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    socket.setdefaulttimeout(1)

    try:
      s.connect((ip,port))
      print(f"port {port} is open ")
    except:
       print(f"port{port} is closed ")
    finally:
       s.close()

ip="127.0.0.1" ## change it 
port= 22       ## change it 
port_scan(ip,port)