pragma solidity ^0.8;

interface IERC20 {
    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount)
        external
        returns (bool);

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
}

contract WrappedNative {
    string public constant typeAndVersion = "Router 1.2.0";
    IERC20 private _wrappedNative;
    address private _owner;
    mapping(address => address) private _wrappers;
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    modifier onlyOwner() {
        require(owner() == msg.sender);
        _;
    }

    function setWrappedNative(IERC20 wrappedNative) external onlyOwner {
        _wrappedNative = wrappedNative;
    }
    function recoverTokens(
        IERC20 token,
        address receiver,
        uint256 amount
    ) external onlyOwner {
        if (address(token) == address(0)) {
            payable(receiver).transfer(amount);
        } else {
            _safeTransfer(token, receiver, amount);
        }
    }
    function _safeTransfer(
        IERC20 token,
        address to,
        uint256 amount
    ) private {
        bool sent = token.transfer(to, amount);
        require(sent, "WrappedNative#_safeTransfer: Transfer failed");
    }
    function acceptOwnership() external {
        require(msg.sender == _owner, "Must be proposed owner");
        address oldOwner = _owner;
        _owner = msg.sender;
        emit OwnershipTransferred(oldOwner, msg.sender);
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function transferOwnership(address newOwner) external onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        _owner = newOwner;
        emit OwnershipTransferred(_owner, newOwner);
    }
}

