# Palkeoramix decompiler. 

def storage:
  stor0 is mapping of uint256 at storage 0
  stor1 is mapping of uint256 at storage 1
  stor2 is mapping of uint256 at storage 2
  stor3 is mapping of uint256 at storage 3

def investorInfo(address investorAddr): # not payable
  require calldata.size - 4 >= 32
  if -(block.number - stor1[address(investorAddr)] / 4) + 1440 < 0:
      return stor0[address(investorAddr)] / 10^9, 
             (2 * stor0[address(investorAddr)]) - stor3[address(investorAddr)] / 10^9,
             stor2[address(investorAddr)] / 10^9,
             0,
             stor3[address(investorAddr)] / 10^9
  return stor0[address(investorAddr)] / 10^9, 
         (2 * stor0[address(investorAddr)]) - stor3[address(investorAddr)] / 10^9,
         stor2[address(investorAddr)] / 10^9,
         -(block.number - stor1[address(investorAddr)] / 4) + 1440,
         stor3[address(investorAddr)] / 10^9

def _fallback(?) payable: # default function
  if call.value < 1000:
      if 2 * stor0[caller] > stor3[caller]:
          if block.number - stor1[caller] > 5900:
              stor3[caller] += stor2[caller]
              stor1[caller] = block.number
              call caller with:
                 value stor2[caller] wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
  else:
      call 0x27fe767c1da8a69731c64f15d6ee98ee8af62e72 with:
         value call.value / 10 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if not stor0[caller]:
          stor1[caller] = block.number
      stor0[caller] += call.value
      mem[128 len calldata.size] = call.data[0 len calldata.size]
      mem[calldata.size + 128] = 0
      if stor0[mem[128 len 20]]:
          if mem[128 len 20] != caller:
              stor0[address(mem[128 len 20])] += call.value / 20
              stor2[address(mem[128 len 20])] += call.value / 400
              stor0[caller] += call.value / 20
      stor2[caller] = (2 * stor0[caller]) - stor3[caller] / 40


