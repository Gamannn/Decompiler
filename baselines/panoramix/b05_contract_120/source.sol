# Palkeoramix decompiler. 

const inflateEtherPool = 1

def storage:
  owner is address at storage 0
  newOwner is address at storage 1
  symbol is array of uint256 at storage 2
  name is array of uint256 at storage 3
  decimals is uint8 at storage 4
  totalSupply is uint256 at storage 5
  stor6 is uint256 at storage 6
  stor7 is uint256 at storage 7
  balanceOf is mapping of uint256 at storage 8
  allowance is mapping of uint256 at storage 9
  stor10 is address at storage 10

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return totalSupply

def decimals(): # not payable
  return decimals

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def newOwner(): # not payable
  return newOwner

def allowance(address owner, address spender): # not payable
  require calldata.size - 4 >= 64
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def getPoolBalances(): # not payable
  return eth.balance(this.address), balanceOf[address(this.address)]

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  newOwner = newOwner

def getNextPriceAdjustmentTime(): # not payable
  if block.timestamp < stor6 + stor7:
      return (stor6 + stor7 - block.timestamp)
  else:
      return 0

def acceptOwnership(): # not payable
  require caller == newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner
  newOwner = 0

def getPriceETH_USD(): # not payable
  require ext_code.size(stor10)
  static call stor10.peek() with:
          gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 64
  return ext_call.return_data[0], bool(ext_call.return_data[32])

def approve(address spender, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def burn(uint256 _value): # not payable
  require calldata.size - 4 >= 32
  require _value <= totalSupply
  totalSupply -= _value
  require _value <= balanceOf[caller]
  balanceOf[caller] = _value
  log Burn(
        address from=_value,
        uint256 value=caller)
  return 1

def transferAnyERC20Token(address tokenAddress, uint256 tokens): # not payable
  require calldata.size - 4 >= 64
  require caller == owner
  require ext_code.size(tokenAddress)
  call tokenAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args owner, tokens
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return bool(ext_call.return_data[0])

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 96
  require amount <= balanceOf[address(sender)]
  balanceOf[address(sender)] -= amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  require amount + balanceOf[address(recipient)] >= balanceOf[address(recipient)]
  balanceOf[address(recipient)] += amount
  log 0xfeddf252: amount, sender, recipient
  return 1

def dumpContractCode(): # not payable
  mem[64] = ceil32(ext_code.size(this.address)) + 97
  mem[96] = ext_code.size(this.address)
  mem[128 len ext_code.size(this.address)] = ext_code.copy(this.address, 0 len ext_code.size(this.address))
  mem[ceil32(ext_code.size(this.address)) + 97] = 32
  mem[ceil32(ext_code.size(this.address)) + 129] = ext_code.size(this.address)
  mem[ceil32(ext_code.size(this.address)) + 161 len ceil32(ext_code.size(this.address))] = mem[128 len ceil32(ext_code.size(this.address))]
  if not ext_code.size(this.address) % 32:
      return memory
        from ceil32(ext_code.size(this.address)) + 97
         len ext_code.size(this.address) + 64
  mem[floor32(ext_code.size(this.address)) + ceil32(ext_code.size(this.address)) + 161] = Mask(-(8 * -(ext_code.size(this.address) % 32) + 32) + 256, 0, mem[floor32(ext_code.size(this.address)) + ceil32(ext_code.size(this.address)) + 161])
  return memory
    from ceil32(ext_code.size(this.address)) + 97
     len floor32(ext_code.size(this.address)) + 96

def approveAndCall(address _spender, uint256 _value, bytes _extraData): # not payable
  require calldata.size - 4 >= 96
  require _extraData <= unknown10000000()
  require _extraData + 36 <= calldata.size
  require _extraData.length <= unknown10000000() and _extraData + _extraData.length + 36 <= calldata.size
  allowance[caller][address(_spender)] = _value
  mem[ceil32(_extraData.length) + 128] = _value
  log Approval(address owner, address spender, uint256 value):
               Mask(8 * -ceil32(_extraData.length) + _extraData.length + 32, 0, 0),
               mem[_extraData.length + 160 len -_extraData.length + ceil32(_extraData.length)],
               caller,
               _spender,
  require ext_code.size(_spender)
  call _spender with:
       gas gas_remaining wei
      args caller, _value, this.address, Array(len=_extraData.length, data=_extraData[all])
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return 0, 1

def _fallback(?) payable: # default function
  if call.value:
      require call.value
      require 100000 * call.value / call.value == 100000
  require eth.balance(this.address) > 0
  require eth.balance(this.address)
  if balanceOf[this.address]:
      require balanceOf[this.address]
      require 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / balanceOf[this.address] == 100000 * call.value / eth.balance(this.address)
  require 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000 <= balanceOf[this.address]
  balanceOf[this.address] -= 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000
  require (100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000) + balanceOf[caller] >= balanceOf[caller]
  balanceOf[caller] += 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000
  log gotPEG(
        address caller=call.value,
        uint256 amountGivenEther=100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000,
        uint256 amountReceivedPEG=caller)
  log 0xfeddf252: (100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000), this.address, caller
  if block.timestamp >= stor6 + stor7:
      require ext_code.size(stor10)
      static call stor10.peek() with:
              gas gas_remaining wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 64
      if not ext_call.return_data[32]:
          stor6 = block.timestamp
          log FailedAdjustment()
      else:
          if ext_call.return_data[0]:
              require ext_call.return_data[0]
              require eth.balance(this.address) * ext_call.return_data[0] / ext_call.return_data[0] == eth.balance(this.address)
          require 10^decimals > 0
          require 10^decimals
          if eth.balance(this.address) * ext_call.return_data[0] / 10^decimals > balanceOf[this.address]:
              require balanceOf[this.address] <= eth.balance(this.address) * ext_call.return_data[0] / 10^decimals
              require ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10) + balanceOf[this.address] >= balanceOf[this.address]
              log Inflate(
                    uint256 previousPoolSize=balanceOf[this.address],
                    uint256 amountMinted=(eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10)
              log 0xfeddf252: ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10), 0, this.address
              balanceOf[this.address] += (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10
              require ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10) + totalSupply >= totalSupply
              totalSupply += (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10
          else:
              if eth.balance(this.address) * ext_call.return_data[0] / 10^decimals >= balanceOf[this.address]:
                  log NoAdjustment()
              else:
                  require eth.balance(this.address) * ext_call.return_data[0] / 10^decimals <= balanceOf[this.address]
                  require balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10 <= balanceOf[this.address]
                  log Deflate(
                        uint256 previousPoolSize=balanceOf[this.address],
                        uint256 amountBurned=balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10)
                  log 0xfeddf252: (balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10), this.address, 0
                  balanceOf[this.address] -= balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10
                  require balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10 <= totalSupply
                  totalSupply -= balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10
          stor6 = block.timestamp

def getPEG() payable: 
  if call.value:
      require call.value
      require 100000 * call.value / call.value == 100000
  require eth.balance(this.address) > 0
  require eth.balance(this.address)
  if balanceOf[this.address]:
      require balanceOf[this.address]
      require 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / balanceOf[this.address] == 100000 * call.value / eth.balance(this.address)
  require 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000 <= balanceOf[this.address]
  balanceOf[this.address] -= 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000
  require (100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000) + balanceOf[caller] >= balanceOf[caller]
  balanceOf[caller] += 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000
  log gotPEG(
        address caller=call.value,
        uint256 amountGivenEther=100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000,
        uint256 amountReceivedPEG=caller)
  log 0xfeddf252: (100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000), this.address, caller
  if block.timestamp >= stor6 + stor7:
      require ext_code.size(stor10)
      static call stor10.peek() with:
              gas gas_remaining wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 64
      if not ext_call.return_data[32]:
          stor6 = block.timestamp
          log FailedAdjustment()
      else:
          if ext_call.return_data[0]:
              require ext_call.return_data[0]
              require eth.balance(this.address) * ext_call.return_data[0] / ext_call.return_data[0] == eth.balance(this.address)
          require 10^decimals > 0
          require 10^decimals
          if eth.balance(this.address) * ext_call.return_data[0] / 10^decimals > balanceOf[this.address]:
              require balanceOf[this.address] <= eth.balance(this.address) * ext_call.return_data[0] / 10^decimals
              require ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10) + balanceOf[this.address] >= balanceOf[this.address]
              log Inflate(
                    uint256 previousPoolSize=balanceOf[this.address],
                    uint256 amountMinted=(eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10)
              log 0xfeddf252: ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10), 0, this.address
              balanceOf[this.address] += (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10
              require ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10) + totalSupply >= totalSupply
              totalSupply += (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10
          else:
              if eth.balance(this.address) * ext_call.return_data[0] / 10^decimals >= balanceOf[this.address]:
                  log NoAdjustment()
              else:
                  require eth.balance(this.address) * ext_call.return_data[0] / 10^decimals <= balanceOf[this.address]
                  require balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10 <= balanceOf[this.address]
                  log Deflate(
                        uint256 previousPoolSize=balanceOf[this.address],
                        uint256 amountBurned=balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10)
                  log 0xfeddf252: (balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10), this.address, 0
                  balanceOf[this.address] -= balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10
                  require balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10 <= totalSupply
                  totalSupply -= balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10
          stor6 = block.timestamp
  return 1, 100000 * call.value / eth.balance(this.address) * balanceOf[this.address] / 100000

def getEther(uint256 amount): # not payable
  require calldata.size - 4 >= 32
  require amount + balanceOf[address(this.address)] >= balanceOf[address(this.address)]
  if amount:
      require amount
      require 100000 * amount / amount == 100000
  require amount + balanceOf[address(this.address)] > 0
  require amount + balanceOf[address(this.address)]
  if eth.balance(this.address):
      require eth.balance(this.address)
      require 100000 * amount / amount + balanceOf[address(this.address)] * eth.balance(this.address) / eth.balance(this.address) == 100000 * amount / amount + balanceOf[address(this.address)]
  require amount + balanceOf[this.address] >= balanceOf[this.address]
  balanceOf[this.address] += amount
  require amount <= balanceOf[caller]
  balanceOf[caller] -= amount
  log gotEther(
        address caller=amount,
        uint256 amountGivenPEG=100000 * amount / amount + balanceOf[address(this.address)] * eth.balance(this.address) / 100000,
        uint256 amountReceivedEther=caller)
  log 0xfeddf252: amount, caller, this.address
  call caller with:
     value 100000 * amount / amount + balanceOf[address(this.address)] * eth.balance(this.address) / 100000 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if block.timestamp >= stor6 + stor7:
      require ext_code.size(stor10)
      static call stor10.peek() with:
              gas gas_remaining wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 64
      if not ext_call.return_data[32]:
          stor6 = block.timestamp
          log FailedAdjustment()
      else:
          if ext_call.return_data[0]:
              require ext_call.return_data[0]
              require eth.balance(this.address) * ext_call.return_data[0] / ext_call.return_data[0] == eth.balance(this.address)
          require 10^decimals > 0
          require 10^decimals
          if eth.balance(this.address) * ext_call.return_data[0] / 10^decimals > balanceOf[this.address]:
              require balanceOf[this.address] <= eth.balance(this.address) * ext_call.return_data[0] / 10^decimals
              require ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10) + balanceOf[this.address] >= balanceOf[this.address]
              log Inflate(
                    uint256 previousPoolSize=balanceOf[this.address],
                    uint256 amountMinted=(eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10)
              log 0xfeddf252: ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10), 0, this.address
              balanceOf[this.address] += (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10
              require ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10) + totalSupply >= totalSupply
              totalSupply += (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10
          else:
              if eth.balance(this.address) * ext_call.return_data[0] / 10^decimals >= balanceOf[this.address]:
                  log NoAdjustment()
              else:
                  require eth.balance(this.address) * ext_call.return_data[0] / 10^decimals <= balanceOf[this.address]
                  require balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10 <= balanceOf[this.address]
                  log Deflate(
                        uint256 previousPoolSize=balanceOf[this.address],
                        uint256 amountBurned=balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10)
                  log 0xfeddf252: (balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10), this.address, 0
                  balanceOf[this.address] -= balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10
                  require balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10 <= totalSupply
                  totalSupply -= balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10
          stor6 = block.timestamp
  return 1, 100000 * amount / amount + balanceOf[address(this.address)] * eth.balance(this.address) / 100000

def transfer(address recipient, uint256 amount): # not payable
  require calldata.size - 4 >= 64
  require recipient
  if recipient != this.address:
      require amount <= balanceOf[caller]
      balanceOf[caller] -= amount
      require amount + balanceOf[recipient] >= balanceOf[recipient]
      balanceOf[address(recipient)] = amount + balanceOf[recipient]
      log 0xfeddf252: amount, caller, recipient
  else:
      require amount + balanceOf[address(this.address)] >= balanceOf[address(this.address)]
      if amount:
          require amount
          require 100000 * amount / amount == 100000
      require amount + balanceOf[address(this.address)] > 0
      require amount + balanceOf[address(this.address)]
      if eth.balance(this.address):
          require eth.balance(this.address)
          require 100000 * amount / amount + balanceOf[address(this.address)] * eth.balance(this.address) / eth.balance(this.address) == 100000 * amount / amount + balanceOf[address(this.address)]
      require amount + balanceOf[this.address] >= balanceOf[this.address]
      balanceOf[this.address] += amount
      require amount <= balanceOf[caller]
      balanceOf[caller] -= amount
      log gotEther(
            address caller=amount,
            uint256 amountGivenPEG=100000 * amount / amount + balanceOf[address(this.address)] * eth.balance(this.address) / 100000,
            uint256 amountReceivedEther=caller)
      log 0xfeddf252: amount, caller, this.address
      call caller with:
         value 100000 * amount / amount + balanceOf[address(this.address)] * eth.balance(this.address) / 100000 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if block.timestamp >= stor6 + stor7:
          require ext_code.size(stor10)
          static call stor10.peek() with:
                  gas gas_remaining wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 64
          if not ext_call.return_data[32]:
              stor6 = block.timestamp
              log FailedAdjustment()
          else:
              if ext_call.return_data[0]:
                  require ext_call.return_data[0]
                  require eth.balance(this.address) * ext_call.return_data[0] / ext_call.return_data[0] == eth.balance(this.address)
              require 10^decimals > 0
              require 10^decimals
              if eth.balance(this.address) * ext_call.return_data[0] / 10^decimals > balanceOf[this.address]:
                  require balanceOf[this.address] <= eth.balance(this.address) * ext_call.return_data[0] / 10^decimals
                  require ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10) + balanceOf[this.address] >= balanceOf[this.address]
                  log Inflate(
                        uint256 previousPoolSize=balanceOf[this.address],
                        uint256 amountMinted=(eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10)
                  log 0xfeddf252: ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10), 0, this.address
                  balanceOf[this.address] += (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10
                  require ((eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10) + totalSupply >= totalSupply
                  totalSupply += (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) - balanceOf[this.address] / 10
              else:
                  if eth.balance(this.address) * ext_call.return_data[0] / 10^decimals >= balanceOf[this.address]:
                      log NoAdjustment()
                  else:
                      require eth.balance(this.address) * ext_call.return_data[0] / 10^decimals <= balanceOf[this.address]
                      require balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10 <= balanceOf[this.address]
                      log Deflate(
                            uint256 previousPoolSize=balanceOf[this.address],
                            uint256 amountBurned=balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10)
                      log 0xfeddf252: (balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10), this.address, 0
                      balanceOf[this.address] -= balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10
                      require balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10 <= totalSupply
                      totalSupply -= balanceOf[this.address] - (eth.balance(this.address) * ext_call.return_data[0] / 10^decimals) / 10
              stor6 = block.timestamp
  return 1


