# Palkeoramix decompiler. 

const getPayment = ((eth.balance(this.address) - call.value / 2) + (eth.balance(this.address) - call.value / 4))

def storage:
  stor0 is address at storage 0
  stor1 is uint8 at storage 1 offset 250
  stor1 is uint256 at storage 1
  stor1 is uint256 at storage 1 offset 1
  targetAmount is uint256 at storage 1
  finalBlock is uint256 at storage 2
  stor3 is uint256 at storage 3
  minerAddress is address at storage 4
  target is uint256 at storage 5

def getMiner(): # not payable
  return minerAddress

def getTargetAmount(): # not payable
  return targetAmount

def getFinalBlock(): # not payable
  return finalBlock

def getTarget(): # not payable
  return target

#
#  Regular functions
#

def payout(): # not payable
  if block.number >= finalBlock:
      if block.number >= finalBlock + 11000:
          call stor0 with:
             value eth.balance(this.address) - call.value / 2 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          targetAmount = uint255(stor1.field_1)
          target = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
          stor3 = block.number - 11000
          finalBlock = block.number + 11000
      else:
          call minerAddress with:
             value (eth.balance(this.address) - call.value / 2) + (eth.balance(this.address) - call.value / 4) wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          call stor0 with:
             value eth.balance(this.address) - call.value / 8 wei
               gas 2300 * is_zero(value) wei
          log PaidOut(
                address _staker=minerAddress,
                uint256 _reward=(eth.balance(this.address) - call.value / 2) + (eth.balance(this.address) - call.value / 4))
          Mask(250, 0, stor1.field_0) = eth.balance(this.address) - call.value / 64
          stor1.field_250 % 64 = 0
          target = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
          stor3 = block.number - 11000
          finalBlock = block.number + 11000
          log Status(
                uint256 min=targetAmount,
                uint256 target=target,
                uint256 block=finalBlock)

def _fallback(?) payable: # default function
  if caller == tx.origin:
      if block.number >= finalBlock:
          if block.number >= finalBlock + 11000:
              call stor0 with:
                 value eth.balance(this.address) - call.value / 2 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              targetAmount = uint255(stor1.field_1)
              target = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
              stor3 = block.number - 11000
              finalBlock = block.number + 11000
          else:
              call minerAddress with:
                 value (eth.balance(this.address) - call.value / 2) + (eth.balance(this.address) - call.value / 4) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call stor0 with:
                 value eth.balance(this.address) - call.value / 8 wei
                   gas 2300 * is_zero(value) wei
              log PaidOut(
                    address _staker=minerAddress,
                    uint256 _reward=(eth.balance(this.address) - call.value / 2) + (eth.balance(this.address) - call.value / 4))
              Mask(250, 0, stor1.field_0) = eth.balance(this.address) - call.value / 64
              stor1.field_250 % 64 = 0
              target = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff
              stor3 = block.number - 11000
              finalBlock = block.number + 11000
              log Status(
                    uint256 min=targetAmount,
                    uint256 target=target,
                    uint256 block=finalBlock)
      log NewStake(
            address source=caller,
            uint256 hash=sha3(target, eth.balance(this.address) - call.value, call.value) - call.value,
            uint256 value=call.value,
            uint256 target=target,
            uint256 payment=(eth.balance(this.address) / 2) + (eth.balance(this.address) / 4))
      if call.value >= targetAmount:
          if sha3(target, eth.balance(this.address) - call.value, call.value) - call.value < target:
              target = sha3(target, eth.balance(this.address) - call.value, call.value) - call.value
              minerAddress = caller
              targetAmount = call.value
              finalBlock = (2 * block.number) + -stor3 + 42
              if finalBlock > block.number + 11000:
                  finalBlock = block.number + 11000
              stor3 = block.number
              log NewMiner(
                    address miner=minerAddress,
                    uint256 hash=target,
                    uint256 payment=(eth.balance(this.address) / 2) + (eth.balance(this.address) / 4))
              log Status(
                    uint256 min=targetAmount,
                    uint256 target=target,
                    uint256 block=finalBlock)


