class SubnetCalculator:
    def calculate_network_id_broadcast_address(self, binary_ip, binary_mask, mask):
        #Obtencion del network ID
        result = int(binary_ip,2) & int(binary_mask, 2)
        result_bin = format(result, "032b")
        
        network_id_binary = []
        network_id = []

        for i in range(0,len(result_bin), 8):
            network_id_binary.append(result_bin[i:i+8])
        
        for i in network_id_binary:
            network_id.append(int(i,2))
 
        #Obtencion del broadcast address
        new_mask_binary = ''.join('1' if b == '0' else '0' for b in binary_mask)

        # Broadcast en binario
        broadcast_result = int(result_bin, 2) | int(new_mask_binary, 2)
        broadcast_bin = format(broadcast_result, "032b")

        broadcast_binary = []
        broadcast_address = []

        for i in range(0, len(broadcast_bin), 8):
            broadcast_binary.append(broadcast_bin[i:i+8])

        for i in broadcast_binary:
            broadcast_address.append(int(i, 2))

        network_id_str = ".".join(map(str, network_id))
        broadcast_str = ".".join(map(str, broadcast_address))

        first_host = network_id.copy()
        first_host[-1] += 1
        first_host = ".".join(map(str, first_host))

        last_host = broadcast_address.copy()
        last_host[-1] -= 1
        last_host = ".".join(map(str, last_host))

        hosts = 2 ** (32 - int(mask))

        return network_id_str, broadcast_str, first_host, last_host, hosts