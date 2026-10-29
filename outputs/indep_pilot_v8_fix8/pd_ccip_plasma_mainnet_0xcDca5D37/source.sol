pragma solidity ^0.8;

interface IERC20 {
    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);
}

contract WrappedNative {
    string public constant typeAndVersion = "Router 1.2.0";
    IERC20 private _wrappedNative;
    address private _owner;
    mapping(address => address) private _wrappers;
    mapping(address => bool) private _isWrapper;
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    modifier onlyOwner() {
        require(owner() == msg.sender);
        _;
    }

    function owner() public view returns (address) {
        return _owner;
    }
    function acceptOwnership() external {
        require(msg.sender == _owner);
        emit OwnershipTransferred(_owner, msg.sender);
        _owner = msg.sender;
    }
    function recoverTokens(IERC20 token, address to, uint256 amount) external onlyOwner {
        token.transfer(to, amount);
    }
    function setWrappedNative(IERC20 wrappedNative) external onlyOwner {
        _wrappedNative = wrappedNative;
    }
    function transferOwnership(address newOwner) public virtual onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
}

