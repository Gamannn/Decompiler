pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {
        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

contract FUTR {
    using SafeMath for uint256;
    string public name = "Futereum";
    uint8 public decimals = 0;
    string public symbol = "FUTR";
    address public devAddress = 0xC0D0B1C0E04446A6406060606060606060606060;
    address public designerAddress = 0x4060606060606060606060606060606060606060;
    address public mediaAddress = 0xA060606060606060606060606060606060606060;
    address private partner1Address = 0xB060606060606060606060606060606060606060;
    address private partner2Address = 0xD060606060606060606060606060606060606060;
    address private partner3Address = 0xE060606060606060606060606060606060606060;
    address public reserveAddress = 0xF060606060606060606060606060606060606060;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function changeMedia(address _newAddress) public {
        require(msg.sender == mediaAddress);
        mediaAddress = _newAddress;
    }
    function changeDesigner(address _designer) public {
        require(msg.sender == designerAddress);
        designerAddress = _designer;
    }
    function withDrawFees() public payable {
        uint256 devFee = msg.value.mul(1000).div(10000);
        uint256 designerFee = msg.value.mul(750).div(10000);
        uint256 mediaFee = msg.value.mul(1000).div(10000);
        uint256 partner1Fee = msg.value.mul(1000).div(10000);
        uint256 partner2Fee = msg.value.mul(500).div(10000);
        uint256 partner3Fee = msg.value.mul(1000).div(10000);

        devAddress.transfer(devFee);
        designerAddress.transfer(designerFee);
        mediaAddress.transfer(mediaFee);
        partner1Address.transfer(partner1Fee);
        partner2Address.transfer(partner2Fee);
        partner3Address.transfer(partner3Fee);
        reserveAddress.transfer(msg.value.sub(devFee).sub(designerFee).sub(mediaFee).sub(partner1Fee).sub(partner2Fee).sub(partner3Fee));
    }
    function changePartner1(address _receiver) public {
        require(msg.sender == partner1Address);
        partner1Address = _receiver;
    }
    function changePartner3(address _receiver) public {
        require(msg.sender == partner3Address);
        partner3Address = _receiver;
    }
    function changeDev(address _devAddress) public {
        require(msg.sender == devAddress);
        devAddress = _devAddress;
    }
    function changeReserve(address _receiver) public {
        require(msg.sender == partner3Address);
        reserveAddress = _receiver;
    }
    function changePartner2(address _receiver) public {
        require(msg.sender == partner1Address);
        reserveAddress = _receiver;
    }
    function () public payable {}
}
