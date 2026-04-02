class BinaryMask:
    def bin_mask_address(self,mask):
        mask = (int(mask))
        if mask <= 32:
            large_mask_bin = 32 - mask
            binary_mask_address_one = []
            binary_mask_address_cero = []

            mask_address_one = ""
            mask_address_cero = ""

            for i in range(mask):
                mask_address_one = mask_address_one + "1"
            
            binary_mask_address_one.append(mask_address_one)
            
            for i in range(large_mask_bin):
                mask_address_cero = mask_address_cero + "0"

            binary_mask_address_cero.append(mask_address_cero)
            binary_mask= (binary_mask_address_one[0] + binary_mask_address_cero[0])

            return binary_mask

        else:
            return "Rango de mascara de red superado"