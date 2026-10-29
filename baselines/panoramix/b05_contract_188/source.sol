# Palkeoramix decompiler. 

def storage:
  stor0 is mapping of uint256 at storage 0
  stor1 is mapping of uint256 at storage 1

def _fallback(?) payable: # default function
  stor1[caller] = block.number
  stor0[caller] = call.value

def withdraw(): # not payable
  if caller != tx.origin:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  33,
                  0xfe63616c6c696e672066726f6d20736d617274206973206e6f7420616c6c6f7765,
                  mem[197 len 31]
  if block.number - stor1[caller] <= 100:
      if (100 * stor0[caller]) + (block.number * stor0[caller]) - (stor1[caller] * stor0[caller]) / 100 > 0:
          if (100 * stor0[caller]) + (block.number * stor0[caller]) - (stor1[caller] * stor0[caller]) / 100 <= eth.balance(this.address):
              call caller with:
                 value (100 * stor0[caller]) + (block.number * stor0[caller]) - (stor1[caller] * stor0[caller]) / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              stor0[caller] = 0


