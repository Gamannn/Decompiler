pragma solidity ^0.4.18;

contract CryptoKittiesInterface {
    function balanceOf(address _owner) external view returns (uint256);
}

contract CryptoCatsInterface {
    function getCat(uint40 _id) external constant returns (
        uint40 motherID,
        uint40 fatherID,
        uint40 genes,
        uint40 birthTime,
        uint40 cooldownEndTime,
        uint40 cooldownIndex,
        uint40 generation
    );
}

contract CryptoPupsInterface {
    function getDog(uint40 _id) external constant returns (
        uint40 motherID,
        uint40 fatherID,
        uint40 genes,
        uint40 birthTime,
        uint40 cooldownEndTime,
        uint40 cooldownIndex,
        uint40 generation
    );
}

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256) {
    if (a == 0) {
      return 0;
    }
    uint256 c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract CryptoFarmToken {
    string public name;
    uint8 public decimals;
    string public symbol;
    address private devAddress;
    address private mediaAddress;
    address private designerAddress;
    address private reserveAddress;
    address private partner1Address;
    address private partner2Address;
    address private partner3Address;
    CryptoKittiesInterface private kittyContract;
    CryptoCatsInterface private catContract;
    CryptoPupsInterface private pupContract;
    mapping (address => bool) private adminList;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier onlyAdmin(){
        require(adminList[msg.sender] == true);
        _;
    }

    function changeMedia(address _newMediaAddress) public{
        require(msg.sender == mediaAddress);
        mediaAddress = _newMediaAddress;
    }
    function changeDesigner(address _newAddress) public{
        require(msg.sender == mediaAddress);
        mediaAddress = _newAddress;
    }
    function withDrawFees() public payable{
        devAddress.transfer(SafeMath.div(SafeMath.mul(msg.value, 1000), 10000));
        mediaAddress.transfer(SafeMath.div(SafeMath.mul(msg.value, 750), 10000));
        designerAddress.transfer(SafeMath.div(SafeMath.mul(msg.value, 1000), 10000));
        reserveAddress.transfer(SafeMath.div(SafeMath.mul(msg.value, 1000), 10000));
        partner1Address.transfer(SafeMath.div(SafeMath.mul(msg.value, 400), 10000));
        partner2Address.transfer(SafeMath.div(SafeMath.mul(msg.value, 400), 10000));
        partner3Address.transfer(SafeMath.div(SafeMath.mul(msg.value, 1000), 10000));
    }
    function changePartner1(address _newAddress) public{
        require(msg.sender == partner1Address);
        partner1Address = _newAddress;
    }
    function changePartner3(address _newAddress) public{
        require(msg.sender == partner1Address);
        partner3Address = _newAddress;
    }
    function changeDev(address _newDev) public{
        require(msg.sender == devAddress);
        devAddress = _newDev;
    }
    function changeReserve(address _newReserve) public{
        require(msg.sender == reserveAddress);
        reserveAddress = _newReserve;
    }
    function changePartner2(address _newAddress) public{
        require(msg.sender == partner1Address);
        partner2Address = _newAddress;
    }
    function () payable public {

    }
}

