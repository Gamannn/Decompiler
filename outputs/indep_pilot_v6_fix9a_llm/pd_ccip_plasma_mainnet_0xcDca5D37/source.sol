pragma solidity ^0.8.0;

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount)
        external
        returns (bool);

    function allowance(address owner, address spender)
        external
        view
        returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(
        address sender,
        address recipient,
        uint256 amount
    ) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );

    function name() external pure returns (string memory);

    function symbol() external pure returns (string memory);

    function decimals() external pure returns (uint8);

    function getOwner() external view returns (address);
}

contract WrappedNative is IERC20 {
    string private constant _name = "Rounter 1.2.0";
    string private constant _symbol = "Router";
    uint8 private constant _decimals = 18;
    address private _owner;
    address private _wrappedNativeAddress;
    address private _newOwner;
    mapping(address => uint256) private _balances;
    mapping(address => mapping(address => uint256)) private _allowances;
    uint256 private _totalSupply;
    mapping(uint256 => address) private _idsToTokenHolders;
    uint256[] private _tokenHolderIds;
    mapping(address => uint256) private _holderIdMapping;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    modifier onlyOwner() {
        require(owner() == msg.sender, "Ownable: caller is not the owner");
        _;
    }

    function owner() public view virtual returns (address) {
        return _owner;
    }
    function acceptOwnership() external {
        require(msg.sender == _newOwner, "Must be proposed owner");
        emit OwnershipTransferred(_owner, msg.sender);
        _owner = msg.sender;
        _newOwner = address(0);
    }
    function recoverTokens(IERC20 token, address to, uint256 amount) external onlyOwner {
        token.transfer(to, amount);
    }
    function setWrappedNative(address wrappedNativeAddress) external onlyOwner {
        _wrappedNativeAddress = wrappedNativeAddress;
    }
    function typeAndVersion()
        external
        pure
        override
        returns (string memory)
    {
        return "Router 1.2.0";
    }
    function transferOwnership(address newOwner) public virtual onlyOwner {
        _newOwner = newOwner;
        emit OwnershipTransferred(_owner, newOwner);
    }
}

