pragma solidity ^0.4.24;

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

contract CryptoMakers {
    string public name = "CryptoMakers";
    uint8 public decimals = 0;
    string public symbol = "CMTK";
    address dev = 0xC0B2E00D1A266503340401069460eAd066066000;
    address media = 0x0000000000000000000000000000000000000000;
    address designer = 0x0000000000000000000000000000000000000000;
    address partner1 = 0x0000000000000000000000000000000000000000;
    address partner2 = 0x0000000000000000000000000000000000000000;
    address partner3 = 0x0000000000000000000000000000000000000000;
    address reserve = 0x0000000000000000000000000000000000000000;
    address private withDrawFees = 0x0000000000000000000000000000000000000000;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    modifier isHuman() {
        address _addr = msg.sender;
        require (_addr == tx.origin);
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function changeMedia(address _media) public{
        require(msg.sender == designer);
        media = _media;
    }
    function changeDesigner(address _receiver) public{
        require(msg.sender == media);
        designer = _receiver;
    }
    function withDrawFees() public payable{
        dev.transfer(SafeMath.div(SafeMath.mul(msg.value,3),1000));
        media.transfer(SafeMath.div(SafeMath.mul(msg.value,5),10000));
        designer.transfer(SafeMath.div(SafeMath.mul(msg.value,3),1000));
        partner1.transfer(SafeMath.div(SafeMath.mul(msg.value,3),1000));
        partner2.transfer(SafeMath.div(SafeMath.mul(msg.value,3),1000));
        partner3.transfer(SafeMath.div(SafeMath.mul(msg.value,3),1000));
    }
    function changePartner1(address _partner1) public {
        require(msg.sender == partner1);
        partner1 = _partner1;
    }
    function changePartner3(address _partner3) public{
        require(msg.sender == partner1);
        partner3 = _partner3;
    }
    function changeDev(address _dev) public{
        require(msg.sender == dev);
        dev = _dev;
    }
    function changeReserve(address _reserve) public{
        require(msg.sender == partner1);
        reserve = _reserve;
    }
    function changePartner2(address _partner2) public{
        require(msg.sender == partner2);
        partner2 = _partner2;
    }
    function () public payable {}
}

