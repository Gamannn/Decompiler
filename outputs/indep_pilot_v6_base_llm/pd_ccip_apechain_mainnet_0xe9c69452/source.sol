pragma solidity ^0.8.0;

contract Router {
    string public constant typeAndVersion = "Router 1.2.0";
    IERC20 private immutable wrappedNative;
    address private _owner;
    mapping(address => address) private _recoveryVaults;
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    modifier onlyOwner() {
        require(owner() == msg.sender);
        _;
    }

    function setWrappedNative(IERC20 _wrappedNative) external onlyOwner {
        wrappedNative = _wrappedNative;
    }
    function recoverTokens(IERC20 token, address to, uint256 amount) external onlyOwner {
        if (to == address(0)) {
            revert("Invalid recipient");
        }

        if (address(token) == address(wrappedNative)) {
            wrappedNative.transfer(to, amount);
        } else {
            _safeTransfer(token, to, amount);
        }
    }
    function _safeTransfer(IERC20 token, address to, uint256 value) private {
        bool success = false;
        assembly {

            switch call(gas, token, 0, calldataload(0x04), 0x64, 0x00, 0x00)
            case 0 {
                revert(0x44, 0x20)
            }
            default {
                success := 1
            }
        }
        require(success, "SafeERC20: low-level call failed");
    }
    function acceptOwnership() external {
        require(msg.sender == _owner, "Must be proposed owner");
        _owner = msg.sender;
        emit OwnershipTransferred(_owner, msg.sender);
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function transferOwnership(address newOwner) external onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
}

