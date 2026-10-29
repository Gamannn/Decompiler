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

contract CryptoArt {
    using SafeMath for uint256;
    string private _name;
    uint8 private _decimals;
    string private _symbol;
    address private _dev;
    address private _designer;
    address private _media;
    address private _reserve;
    address private _partner1;
    address private _partner2;
    address private _partner3;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    modifier onlyDevOrDesigner() {
        require(msg.sender == _dev || msg.sender == _designer, "only dev or designer");
        _;
    }
    modifier onlyDevOrDesignerOrMedia() {
        require(msg.sender == _dev || msg.sender == _designer || msg.sender == _media, "only dev or designer or media");
        _;
    }
    modifier onlyDevOrDesignerOrMediaOrReserve() {
        require(msg.sender == _dev || msg.sender == _designer || msg.sender == _media || msg.sender == _reserve, "only dev or designer or media or reserve");
        _;
    }
    modifier onlyDevOrDesignerOrMediaOrReserveOrPartners() {
        require(msg.sender == _dev || msg.sender == _designer || msg.sender == _media || msg.sender == _reserve || msg.sender == _partner1 || msg.sender == _partner2 || msg.sender == _partner3, "only dev or designer or media or reserve or partners");
        _;
    }

    function changeMedia(address newAddress) external {
        require(msg.sender == _media, "only media");
        _media = newAddress;
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function changeDesigner(address _newAddress) external onlyDevOrDesigner {
        _designer = _newAddress;
    }
    function changePartner1(address partner1) external {
        require(msg.sender == _partner1);
        _partner1 = partner1;
    }
    function changePartner3(address _newAddress) external {
        require(msg.sender == _reserve);
        _partner3 = _newAddress;
    }
    function changeDev(address newDev) external {
        require(msg.sender == _dev);
        _dev = newDev;
    }
    function symbol()
        public
        view
        returns (
            string memory
        )
    {
        return _symbol;
    }
    function changeReserve(address _newAddress) external {
        require(msg.sender == _reserve);
        _reserve = _newAddress;
    }
    function changePartner2(address _newAddress) external {
        require(msg.sender == _reserve);
        _partner2 = _newAddress;
    }
    function () external payable {}
    function name()
        public
        view
        returns (
            string memory
        )
    {
        return _name;
    }
}

// dropped 1 malformed fragment(s) from the model output
