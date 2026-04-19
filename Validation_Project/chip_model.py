class VirtualChip:
    def __init__(self):
        # Configuration Registers (8-bit)
        self.control_reg = 0x00 
        self.data_reg = 0x00

    def write_control(self, value):
        """ Update Control Register with built-in logic check """
        self.control_reg = value & 0xFF
        
        # HW LOGIC BUG: Crosstalk between Bit 1 and Bit 7 triggers Bit 2
        if (self.control_reg & (1 << 1)) and (self.control_reg & (1 << 7)):
            self.control_reg |= (1 << 2)  
            print("[HW-SYSTEM] WARNING: Internal logic error detected!")
            
        print(f"[HW] Control Register updated to: {bin(self.control_reg)}")

    def read_status(self):
        """ Returns current register state """
        return self.control_reg

    # --- BITWISE FUNCTIONALITIES ---

    def is_power_on(self):
        """ Check Bit 0 status (Power State) """
        return (self.control_reg & (1 << 0)) != 0

    def set_power_save(self, enable):
        """ Modify Bit 1 (Power Save Mode) using OR/AND-NOT """
        if enable:
            self.control_reg |= (1 << 1)
        else:
            self.control_reg &= ~(1 << 1)

    def trigger_reset(self):
        """ Execute System Reset via Bit 2 """
        self.control_reg |= (1 << 2)
        # Post-Reset: Clear all bits
        self.control_reg = 0x00
        print("[HW] System Reset Triggered!")

    def enable_interrupts(self):
        """ Enable Interrupts via Bit 7 """
        self.control_reg |= (1 << 7)