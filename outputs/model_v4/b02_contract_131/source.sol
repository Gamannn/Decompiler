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

contract PPTToken {
    using SafeMath for uint256;
    string private constant _name = "PPT Token";
    string private constant _symbol = "PPT";
    uint8 private constant _decimals = 18;
    address private _devAddress;
    address private _mediaAddress;
    address private _designerAddress;
    address private _partner1Address;
    address private _partner2Address;
    address private _partner3Address;
    address private _reserveAddress;
    uint256 private _totalSupply;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowed;
    bool private _withDrawFees = false;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    event Mint(address indexed account, uint256 amount);
    event Burn(address indexed account, uint256 amount);
    modifier onlyDev() {
        require(msg.sender == _devAddress, "only dev can do this");
        _;
    }
    modifier onlyMedia() {
        require(msg.sender == _mediaAddress, "only media can do this");
        _;
    }
    modifier onlyDesigner() {
        require(msg.sender == _designerAddress, "only designer can do this");
        _;
    }
    modifier onlyPartner1() {
        require(msg.sender == _partner1Address, "only partner1 can do this");
        _;
    }
    modifier onlyPartner2() {
        require(msg.sender == _partner2Address, "only partner2 can do this");
        _;
    }
    modifier onlyPartner3() {
        require(msg.sender == _partner3Address, "only partner3 can do this");
        _;
    }
    modifier onlyReserve() {
        require(msg.sender == _reserveAddress, "only reserve can do this");
        _;
    }

    function changeMedia(address newMediaAddress) external onlyMedia {
        _mediaAddress = newMediaAddress;
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function changeDesigner(address newDesignerAddress) external onlyDev {
        _designerAddress = newDesignerAddress;
    }
    function changePartner1(address newAddress) external onlyPartner1 {
        _partner1Address = newAddress;
    }
    function changePartner3(address newAddress) external onlyPartner3 {
        _partner3Address = newAddress;
    }
    function changeDev(address newAddress) external onlyDev {
        _devAddress = newAddress;
    }
    function symbol() public view returns(string) {
        return _symbol;
    }
    function changeReserve(address newReserve) external onlyReserve {
        _reserveAddress = newReserve;
    }
    function changePartner2(address newPartner2Address) external onlyPartner1 {
        _partner2Address = newPartner2Address;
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
