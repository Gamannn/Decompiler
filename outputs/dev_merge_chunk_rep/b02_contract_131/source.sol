pragma solidity ^0.4.24;

contract CryptoKittiesInterface {
    function getKitty(uint256 _id) external view returns (
        uint256 genes,
        uint256 birthTime,
        uint256 cooldownEndTime,
        uint256 matronId,
        uint256 sireId,
        uint256 siringWithId,
        uint256 generation,
        uint256 cooldownIndex);
}

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
    if (a == 0) {
      return 0;
    }
    c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    return a / b;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
    c = a + b;
    assert(c >= a);
    return c;
  }
}

contract CryptoCats {
    string public name;
    uint8 public decimals;
    string public symbol;
    address owner;
    address devAddress;
    address mediaAddress;
    address designerAddress;
    address partner1Address;
    address partner2Address;
    address partner3Address;
    address reserveAddress;
    CryptoKittiesInterface kittyContract;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function changeMedia(address _newMedia) public{
        require(msg.sender==mediaAddress);
        mediaAddress = _newMedia;
    }
    function changeDesigner(address _newDesigner) public{
        require(msg.sender==devAddress);
        devAddress = _newDesigner;
    }
    function withDrawFees() public payable{
        uint256 totalFee = msg.value.mul(1000).div(10000);

        uint256 ownerFee = totalFee.mul(10000).div(10000 - 1000 - 1000 - 1000 - 1000 - 1000);
        uint256 devFee = totalFee.mul(10000).div(10000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000);
        uint256 mediaFee = totalFee.mul(10000).div(10000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000);
        uint256 designerFee = totalFee.mul(10000).div(10000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000);
        uint256 partner1Fee = totalFee.mul(10000).div(10000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000);
        uint256 partner2Fee = totalFee.mul(10000).div(10000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000);
        uint256 partner3Fee = totalFee.mul(10000).div(10000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000 - 1000);

        owner.transfer(ownerFee);
        devAddress.transfer(devFee);
        mediaAddress.transfer(mediaFee);
        designerAddress.transfer(designerFee);
        partner1Address.transfer(partner1Fee);
        partner2Address.transfer(partner2Fee);
        partner3Address.transfer(partner3Fee);
        reserveAddress.transfer(totalFee.sub(ownerFee).sub(devFee).sub(mediaFee).sub(designerFee).sub(partner1Fee).sub(partner2Fee).sub(partner3Fee));
    }
    function changePartner1(address _newAddress) public{
        require(msg.sender == partner1Address);
        partner1Address = _newAddress;
    }
    function changePartner3(address _newAddress) public{
        require(msg.sender == partner1Address);
        partner3Address = _newAddress;
    }
    function changeDev(address _newAddress) public onlyOwner{
        devAddress = _newAddress;
    }
    function changeReserve(address _newAddress) public onlyOwner{
        reserveAddress = _newAddress;
    }
    function changePartner2(address _newAddress) public{
        require(msg.sender == partner1Address);
        partner2Address = _newAddress;
    }
    function () payable {}
}

