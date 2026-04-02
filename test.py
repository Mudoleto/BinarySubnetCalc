from Tools.binsubnet import BinaryMask
from Tools.binip import BinaryIp
from Tools.calculate_id_broadcast_address import SubnetCalculator

if __name__ == "__main__":
    direccion_ip = input("Direccion Ip:")
    instancia = BinaryIp()
    binario_ip = instancia.ip_to_binary(direccion_ip)

    mascara_red = input("Mascara de red:")
    instancia = BinaryMask()
    binario_mask = instancia.bin_mask_address(mascara_red)
 
    instancia = SubnetCalculator()
    network_id, broadcast_address,first_host, last_host, hosts = instancia.calculate_network_id_broadcast_address(binario_ip, binario_mask, mascara_red)

    print(f"""
    IP address: {direccion_ip}
    Subnet Mask: {mascara_red}
    Network ID: {network_id}
    Broadcast: {broadcast_address}
    First Host: {first_host}
    Last Host: {last_host}
    Usable Hosts: {hosts}
    """)
    
    