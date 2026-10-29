pragma solidity ^0.4.24;

contract GOGToken {
    string public name = "GOG Token";
    uint8 public decimals = 18;
    string public symbol = "GOG";
    address private devAddress;
    address private designerAddress;
    address private mediaAddress;
    address private reserveAddress;
    address private partner1Address;
    address private partner2Address;
    address private partner3Address;
    address private feesAddress;
    modifier onlyDev(){
        require(msg.sender == devAddress);
        _;
    }
    modifier onlyDesigners(){
        require((msg.sender == designerAddress)||(msg.sender == devAddress));
        _;
    }
    modifier onlyMedia(){
        require((msg.sender == mediaAddress)||(msg.sender == devAddress));
        _;
    }
    modifier onlyReserve(){
        require((msg.sender == reserveAddress)||(msg.sender == devAddress));
        _;
    }
    modifier onlyPartners(){
        require(((msg.sender == partner1Address)||(msg.sender == partner2Address)||(msg.sender == partner3Address))||(msg.sender == devAddress));
        _;
    }
    modifier onlyFees(){
        require((msg.sender == feesAddress)||(msg.sender == devAddress));
        _;
    }

    function changeMedia(address _newMedia) public onlyMedia{
        mediaAddress = _newMedia;
    }
    function changeDesigner(address _newDesigner) public onlyDesigners{
        designerAddress = _newDesigner;
    }
    function withDrawFees() public payable{
        devAddress.transfer(mul(msg.value,3)/1000);
        designerAddress.transfer(mul(msg.value,750)/10000);
        mediaAddress.transfer(mul(msg.value,1000)/10000);
        reserveAddress.transfer(mul(msg.value,1000)/10000);
        partner1Address.transfer(mul(msg.value,5000)/10000);
        partner2Address.transfer(mul(msg.value,5000)/10000);
        partner3Address.transfer(mul(msg.value,5000)/10000);

    }
    function mul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        require(a == 0 || c / a == b);
        return c;
    }
    function changePartner1(address _partner1Address) public{
        require(msg.sender == partner1Address);
        partner1Address = _partner1Address;
    }
    function changePartner3(address _partner3Address) public{
        require(msg.sender == partner3Address);
        partner3Address = _partner3Address;
    }
    function changeDev(address _devAddress) public onlyDev{
        devAddress = _devAddress;
    }
    function changeReserve(address _reserveAddress) public onlyReserve{
        reserveAddress = _reserveAddress;
    }
    function changePartner2(address _partner2Address) public{
        require(msg.sender == partner1Address);
        partner2Address = _partner2Address;
    }
    function () payable{}
}

