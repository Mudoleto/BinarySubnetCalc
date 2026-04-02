class BinaryIp:
    def ip_to_binary(self, ip_address):
        binary_ip = []
        direcction_bin_ip = ""

        ip_parts = ip_address.split(".")
        ip_parts = [int(part) for part in ip_parts]

        for i in ip_parts:
            i = format(i, '08b')
            binary_ip.append(i)
        
        for i in binary_ip:
            direcction_bin_ip = direcction_bin_ip + i
        
        return direcction_bin_ip