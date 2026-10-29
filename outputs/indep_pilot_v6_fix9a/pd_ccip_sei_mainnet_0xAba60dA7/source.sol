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

            switch call(gas, token, 0, add(token.slot, 0x20), 0, 0, 0)
            case 0 {

                revert(0, 0)
            }
            default {

                returndatacopy(0, 0, returndatasize())

                switch returndatasize()
                case 32 {
                    success := eq(mload(0), 1)
                }
                default {
                    revert(0, 0)
                }
            }
        }

        if (!success) {
            revert("ERC20: transfer failed");
        }
    }
    function acceptOwnership() external {
        require(msg.sender == _owner, "Must be proposed owner");
        _transferOwnership(msg.sender);
    }
    function _transferOwnership(address newOwner) internal virtual {
        address oldOwner = _owner;
        _owner = newOwner;
        emit OwnershipTransferred(oldOwner, newOwner);
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function transferOwnership(address newOwner) external onlyOwner {
        _transferOwnership(newOwner);
    }
}

