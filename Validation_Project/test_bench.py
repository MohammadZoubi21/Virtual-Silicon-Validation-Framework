import logging
from chip_model import VirtualChip

# --- STEP 1: LOGGING CONFIGURATION ---
# Setup the logger to save results into a local file with timestamps
logging.basicConfig(
    filename='validation_results.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def start_testing():
    """ Initialize Hardware Model and Execute Test Sequences """
    chip = VirtualChip()
    
    # --- STEP 2: TEST EXECUTION & LOGGING ---
    logging.info("Validation Sequence Started")
    
    # Define Target Value (Triggering the hidden bug)
    val = 0x82 
    
    # Action: Write value to the virtual hardware
    chip.write_control(val)
    
    # Validation: Read back and compare actual vs. expected
    res = chip.read_status()
    
    if res == val:
        logging.info(f"TEST PASS: Value {hex(res)} verified")
    else:
        # Log failure as ERROR for the Parser to detect
        logging.error(f"TEST FAIL: Expected {hex(val)} but received {hex(res)}")

if __name__ == "__main__":
    start_testing()