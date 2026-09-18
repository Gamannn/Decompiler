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

contract CryptoArtToken {
    using SafeMath for uint256;
    string public name;
    uint8 public decimals;
    string public symbol;
    address private _owner;
    address private _dev;
    address private _designer;
    address private _media;
    address private _partner1;
    address private _partner2;
    address private _partner3;
    address private _reserve;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier onlyDev() {
        require(msg.sender == _dev);
        _;
    }
    modifier onlyDesigner() {
        require(msg.sender == _designer);
        _;
    }
    modifier onlyMedia() {
        require(msg.sender == _media);
        _;
    }
    modifier onlyPartner1() {
        require(msg.sender == _partner1);
        _;
    }
    modifier onlyPartner2() {
        require(msg.sender == _partner2);
        _;
    }
    modifier onlyPartner3() {
        require(msg.sender == _partner3);
        _;
    }
    modifier onlyReserve() {
        require(msg.sender == _reserve);
        _;
    }

    function changeMedia(address newAddress) external onlyMedia {
        _media = newAddress;
    }
    function changeDesigner(address newAddress) external onlyDev {
        _designer = newAddress;
    }
    function changePartner1(address newAddress) external onlyPartner1 {
        _partner1 = newAddress;
    }
    function changePartner3(address newAddress) external onlyPartner3 {
        _partner3 = newAddress;
    }
    function changeDev(address newDev) external onlyDev {
        _dev = newDev;
    }
    function changeReserve(address newAddress) external onlyPartner3 {
        _reserve = newAddress;
    }
    function changePartner2(address newAddress) external onlyPartner1 {
        _partner2 = newAddress;
    }
    function () external payable {}
}

// dropped 1 malformed fragment(s) from the model output
