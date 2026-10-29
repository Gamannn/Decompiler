# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  auctionCreationReward is uint256 at storage 1
  stor2 is mapping of uint8 at storage 2
  numberOfWhitelistedKitties is uint256 at storage 3
  startingSiringPriceForKitty is mapping of uint256 at storage 4
  globalEndingSiringPrice is uint256 at storage 5
  globalAuctionDuration is uint256 at storage 6
  kittyCoreAddress is address at storage 7
  kittySiresAddress is address at storage 8

def kittyCoreAddress(): # not payable
  return kittyCoreAddress

def startingSiringPriceForKitty(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  return startingSiringPriceForKitty[_param1]

def globalEndingSiringPrice(): # not payable
  return globalEndingSiringPrice

def kittySiresAddress(): # not payable
  return kittySiresAddress

def numberOfWhitelistedKitties(): # not payable
  return numberOfWhitelistedKitties

def owner(): # not payable
  return owner

def auctionCreationReward(): # not payable
  return auctionCreationReward

def globalAuctionDuration(): # not payable
  return globalAuctionDuration

def kittyIsWhitelisted(uint256 _param1): # not payable
  require calldata.size - 4 >= 32
  return bool(stor2[_param1])

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def isOwner(): # not payable
  return (caller == owner)

def renounceOwnership(): # not payable
  require caller == owner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=0)
  owner = 0

def ownerChangeGlobalAuctionDuration(uint256 _newGlobalAuctionDuration): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  globalAuctionDuration = _newGlobalAuctionDuration

def ownerChangeAuctionCreationReward(uint256 _newAuctionCreationReward): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  auctionCreationReward = _newAuctionCreationReward

def ownerChangeGlobalEndingSiringPrice(uint256 _newGlobalEndingSiringPrice): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  globalEndingSiringPrice = _newGlobalEndingSiringPrice

def emergencyWithdraw(): # not payable
  require caller == owner
  call caller with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def ownerChangeStartingSiringPrice(uint256 _kittyId, uint256 _newStartingSiringPrice): # not payable
  require calldata.size - 4 >= 64
  require caller == owner
  startingSiringPriceForKitty[_kittyId] = _newStartingSiringPrice

def transferOwnership(address newOwner): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  require newOwner
  log OwnershipTransferred(
        address previousOwner=owner,
        address newOwner=newOwner)
  owner = newOwner

def ownerCancelSiringAuction(uint256 _kittyId): # not payable
  require calldata.size - 4 >= 32
  require caller == owner
  require ext_code.size(kittySiresAddress)
  call kittySiresAddress.cancelAuction(uint256 _tokenId) with:
       gas gas_remaining wei
      args _kittyId
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def ownerWithdrawKitty(address _destination, uint256 _kittyId): # not payable
  require calldata.size - 4 >= 64
  require caller == owner
  require ext_code.size(kittyCoreAddress)
  call kittyCoreAddress.transfer(address recipient, uint256 amount) with:
       gas gas_remaining wei
      args address(_destination), _kittyId
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def ownerWhitelistKitty(uint256 _kittyId, bool _whitelist): # not payable
  require calldata.size - 4 >= 64
  require caller == owner
  if bool(stor2[_kittyId]) == _whitelist:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  53,
                  0xfe6b6974747920616c72656164792068616420746861742076616c756520666f72206974732077686974656c697374207374617475,
                  mem[217 len 11]
  stor2[_kittyId] = uint8(_whitelist)
  if not _whitelist:
      require 1 <= numberOfWhitelistedKitties
      numberOfWhitelistedKitties--
  else:
      require numberOfWhitelistedKitties + 1 >= numberOfWhitelistedKitties
      numberOfWhitelistedKitties++

def createAuction(uint256 _kittyId): # not payable
  require calldata.size - 4 >= 32
  if bool(stor2[_kittyId]) != 1:
      revert with 0, 'kitty is not whitelisted'
  require ext_code.size(kittyCoreAddress)
  call kittyCoreAddress.createSiringAuction(uint256 _monsterId, uint256 _startingPrice, uint256 _endingPrice, uint256 _duration) with:
       gas gas_remaining wei
      args 0, uint32(_kittyId), startingSiringPriceForKitty[_kittyId], globalEndingSiringPrice, globalAuctionDuration
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if eth.balance(this.address) >= auctionCreationReward:
      call caller with:
         value auctionCreationReward wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]

def ownerWithdrawAllEarnings(): # not payable
  require caller == owner
  if not auctionCreationReward:
      if eth.balance(this.address) > 0:
          require 0 <= eth.balance(this.address)
          call caller with:
             value eth.balance(this.address) wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
  else:
      require auctionCreationReward
      require auctionCreationReward * numberOfWhitelistedKitties / auctionCreationReward == numberOfWhitelistedKitties
      if eth.balance(this.address) > auctionCreationReward * numberOfWhitelistedKitties:
          require auctionCreationReward * numberOfWhitelistedKitties <= eth.balance(this.address)
          call caller with:
             value eth.balance(this.address) - (auctionCreationReward * numberOfWhitelistedKitties) wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]


