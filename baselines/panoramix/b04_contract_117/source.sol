# Palkeoramix decompiler. 

def storage:
  ownerChanged is uint8 at storage 0 offset 160
  ethResources is uint8 at storage 0 offset 168
  stor0 is uint128 at storage 0 offset 168
  stor0 is uint128 at storage 0 offset 160
  walletAddress is address at storage 0
  endTime is uint256 at storage 1
  ethCommission is uint256 at storage 2

def ethResources(): # not payable
  return bool(ethResources)

def endTime(): # not payable
  return endTime

def wallet(): # not payable
  return walletAddress

def ethCommission(): # not payable
  return ethCommission

def ownerChanged(): # not payable
  return bool(ownerChanged)

#
#  Regular functions
#

def setWallet() payable: 
  require not ownerChanged
  require caller == walletAddress
  Mask(96, 0, stor0.field_160) = 1
  walletAddress = 0x3036701878bef791fdce9cb95a99278eed5cf2ec

def transferTokens(address token, address destination, uint256 amount) payable: 
  require caller == walletAddress
  if not ownerChanged:
      require endTime >= block.timestamp
  require ext_code.size(destination)
  call destination.transfer(address recipient, uint256 amount) with:
       gas gas_remaining - 710 wei
      args address(token), amount
  require ext_call.success

def transferEth(address walletToTransfer, uint256 weiAmount) payable: 
  require caller == walletAddress
  require walletToTransfer
  require eth.balance(this.address) >= weiAmount
  require walletToTransfer != this.address
  if not ownerChanged:
      require endTime >= block.timestamp
  call walletToTransfer with:
     value weiAmount wei
       gas gas_remaining - 34710 wei
  require ext_call.success
  log ContractEthTransfer(
        address walletToTransfer=weiAmount,
        uint256 weiAmount=walletToTransfer)

def _fallback(?) payable: # default function
  require call.value
  require eth.balance(this.address) <= 5 * 10^16
  require not ethResources
  log ContractEthReceived(
        address from=call.value,
        uint256 weiAmount=caller)
  if eth.balance(this.address) == 5 * 10^16:
      Mask(88, 0, stor0.field_168) = 1
      if not eth.balance(this.address):
          call 0xeb0199f3070e86ea6df6e3b4a7862c28a7574be0 with:
               gas 2300 wei
          require ext_call.success
          require ethCommission >= ethCommission
          stop
      require eth.balance(this.address)
      require 5 * eth.balance(this.address) / eth.balance(this.address) == 5
      call 0xeb0199f3070e86ea6df6e3b4a7862c28a7574be0 with:
         value 5 * eth.balance(this.address) / 100 wei
           gas 2300 * is_zero(value) wei
      require ext_call.success
      require ethCommission + (5 * eth.balance(this.address) / 100) >= ethCommission
      ethCommission += 5 * eth.balance(this.address) / 100


