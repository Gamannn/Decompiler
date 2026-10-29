pragma solidity ^0.4.24;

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

contract ArtToken {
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
    modifier onlyDev(){
        require(msg.sender == devAddress);
        _;
    }
    modifier onlyMedia(){
        require(msg.sender == mediaAddress);
        _;
    }
    modifier onlyDesigner(){
        require(msg.sender == designerAddress);
        _;
    }
    modifier onlyReserve(){
        require(msg.sender == reserveAddress);
        _;
    }
    modifier onlyPartner1(){
        require(msg.sender == partner1Address);
        _;
    }
    modifier onlyPartner2(){
        require(msg.sender == partner2Address);
        _;
    }
    modifier onlyPartner3(){
        require(msg.sender == partner3Address);
        _;
    }

    function changeMedia(address _receiver) public onlyMedia{
        mediaAddress = _receiver;
    }
    function changeDesigner(address _designerAddress) public onlyMedia{
        designerAddress = _designerAddress;
    }
    function withDrawFees() public payable{
        uint feeToDev = msg.value.mul(1000).div(10000);
        uint feeToMedia = msg.value.mul(750).div(10000);
        uint feeToDesigner = msg.value.mul(1000).div(10000);
        uint feeToReserve = msg.value.mul(500).div(10000);
        uint feeToPartner1 = msg.value.mul(500).div(10000);
        uint feeToPartner2 = msg.value.mul(500).div(10000);
        uint feeToPartner3 = msg.value.mul(500).div(10000);

        devAddress.transfer(feeToDev);
        mediaAddress.transfer(feeToMedia);
        designerAddress.transfer(feeToDesigner);
        reserveAddress.transfer(feeToReserve);
        partner1Address.transfer(feeToPartner1);
        partner2Address.transfer(feeToPartner2);
        partner3Address.transfer(feeToPartner3);
    }
    function changePartner1(address _partner1Address) public
        onlyPartner1()
    {
        partner1Address = _partner1Address;
    }
    function changePartner3(address _receiver) public
    onlyPartner3()
    {
        partner3Address = _receiver;
    }
    function changeDev(address _devAddress) public onlyDev{
        devAddress = _devAddress;
    }
    function changeReserve(address _newReserve) public
    onlyReserve{
        reserveAddress = _newReserve;
    }
    function changePartner2(address _partner2Address) public
    onlyPartner1{
        partner2Address = _partner2Address;
    }
    function () payable {}
}

