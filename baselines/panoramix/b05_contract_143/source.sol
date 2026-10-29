# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  kyberContractAddress is address at storage 1
  destErc20Address is address at storage 2

def kyberContract(): # not payable
  return kyberContractAddress

def destErc20(): # not payable
  return destErc20Address

def owner(): # not payable
  return owner

#
#  Regular functions
#

def destroy(): # not payable
  require caller == owner
  selfdestruct(owner)

def destroyAndSend(address _recipient): # not payable
  require caller == owner
  selfdestruct(_recipient)

def _fallback(?) payable: # default function
  stop

def setKyberNetworkContract(address _kyberNetworkContract): # not payable
  require caller == owner
  kyberContractAddress = _kyberNetworkContract

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def burn(uint256 id1, uint256 id2, uint256 id3): # not payable
  require ext_code.size(kyberContractAddress)
  if not id1:
      if id2:
          if id3:
              call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                 value eth.balance(this.address) wei
                   gas gas_remaining wei
                  args 0, 4008636142, eth.balance(this.address), destErc20Address, this.address, id2, id3, 0
          else:
              call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                 value eth.balance(this.address) wei
                   gas gas_remaining wei
                  args 0, 4008636142, eth.balance(this.address), destErc20Address, this.address, id2, 1, 0
      else:
          if id3:
              call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                 value eth.balance(this.address) wei
                   gas gas_remaining wei
                  args 0, 4008636142, eth.balance(this.address), destErc20Address, this.address, -1, id3, 0
          else:
              call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                 value eth.balance(this.address) wei
                   gas gas_remaining wei
                  args 0, 4008636142, eth.balance(this.address), destErc20Address, this.address, -1, 1, 0
  else:
      if id1 >= eth.balance(this.address):
          if id2:
              if id3:
                  call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                     value eth.balance(this.address) wei
                       gas gas_remaining wei
                      args 0, 4008636142, eth.balance(this.address), destErc20Address, this.address, id2, id3, 0
              else:
                  call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                     value eth.balance(this.address) wei
                       gas gas_remaining wei
                      args 0, 4008636142, eth.balance(this.address), destErc20Address, this.address, id2, 1, 0
          else:
              if id3:
                  call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                     value eth.balance(this.address) wei
                       gas gas_remaining wei
                      args 0, 4008636142, eth.balance(this.address), destErc20Address, this.address, -1, id3, 0
              else:
                  call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                     value eth.balance(this.address) wei
                       gas gas_remaining wei
                      args 0, 4008636142, eth.balance(this.address), destErc20Address, this.address, -1, 1, 0
      else:
          if id2:
              if id3:
                  call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                     value id1 wei
                       gas gas_remaining wei
                      args 0, 4008636142, id1, destErc20Address, this.address, id2, id3, 0
              else:
                  call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                     value id1 wei
                       gas gas_remaining wei
                      args 0, 4008636142, id1, destErc20Address, this.address, id2, 1, 0
          else:
              if id3:
                  call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                     value id1 wei
                       gas gas_remaining wei
                      args 0, 4008636142, id1, destErc20Address, this.address, -1, id3, 0
              else:
                  call kyberContractAddress.trade(address src, uint256 srcAmount, address dest, address destAddress, uint256 maxDestAmount, uint256 minConversionRate, address walletId) with:
                     value id1 wei
                       gas gas_remaining wei
                      args 0, 4008636142, id1, destErc20Address, this.address, -1, 1, 0
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(destErc20Address)
  call destErc20Address.burn(uint256 _value) with:
       gas gas_remaining wei
      args ext_call.return_data[0]
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  return ext_call.return_data[0]


