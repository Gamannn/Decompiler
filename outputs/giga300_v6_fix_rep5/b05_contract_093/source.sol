pragma solidity ^0.5.10;

library SafeMath {
    uint private constant MAX_UINT = 2 ** 256 - 1;

    function mul(uint x, uint y) internal pure returns (uint z) {
        if (x == 0) {
            return 0;
        }
        require(y <= MAX_UINT / x);
        z = x * y;
    }

    function div(uint x, uint y) internal pure returns (uint z) {
        require(y > 0);
        z = x / y;
    }

    function sub(uint x, uint y) internal pure returns (uint z) {
        require(x >= y);
        z = x - y;
    }

    function add(uint x, uint y) internal pure returns (uint z) {
        require(x <= MAX_UINT - y);
        z = x + y;
    }

}

interface IERC20 {
    function totalSupply() external view returns (uint);

    function balanceOf(address owner) external view returns (uint);

    function allowance(address owner, address spender) external view returns (uint);

    function transfer(address to, uint value) external returns (bool);

    function approve(address spender, uint value) external returns (bool);

    function transferFrom(address from, address to, uint value) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint value);

    event Approval(address indexed owner, address indexed spender, uint value);
}

library ECRecovery {

    function recover(bytes32 hash, bytes memory sig) internal pure returns (address) {
        bytes32 r;
        bytes32 s;
        uint8 v;

        if (sig.length != 65) {
            return (address(0));
        }

        assembly {
            r := mload(add(sig, 32))
            s := mload(add(sig, 64))
            v := byte(0, mload(add(sig, 96)))
        }

        if (v < 27) {
            v += 27;
        }

        if (v != 27 && v != 28) {
            return (address(0));
        } else {

            return ecrecover(hash, v, r, s);
        }
    }

    function toEthSignedMessageHash(bytes32 hash) internal pure returns (bytes32) {

        return keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", hash));
    }
}

contract MarginManager {
    uint private constant MAX_UINT = 2 ** 256 - 1;
    address private constant ETH_ADDRESS = address(0);
    uint private constant MIN_CAPITAL = 1 ether / 1000;
    uint private constant MAX_CAPITAL = 1 ether * 1000000;
    uint private constant MIN_MARGIN_RATIO = 10000;
    uint private constant MAX_MARGIN_RATIO = 1000000;
    uint private constant MIN_LEVERAGE = 10000;
    uint private constant MAX_LEVERAGE = 1000000;
    uint private constant MIN_PRICE_IMPACT = 10000;
    uint private constant MAX_PRICE_IMPACT = 1000000;
    uint private constant MIN_FEE = 1 ether / 1000000;
    uint private constant MAX_FEE = 1 ether / 100;
    uint private constant MIN_LIQUIDITY = 1 ether / 1000000;
    uint private constant MAX_LIQUIDITY = 1 ether / 1000;
    uint private constant MIN_SWAP_AMOUNT = 1 ether / 1000000;
    uint private constant MAX_SWAP_AMOUNT = 1 ether / 1000;
    uint private constant MIN_SWAP_SLIPPAGE = 10000;
    uint private constant MAX_SWAP_SLIPPAGE = 1000000;
    uint private constant MIN_SWAP_DEADLINE = 1 hours;
    uint private constant MAX_SWAP_DEADLINE = 1 weeks;
    uint private constant MIN_SWAP_MIN_RETURN = 1 ether / 1000000;
    uint private constant MAX_SWAP_MIN_RETURN = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_RETURN = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_SPREAD = 10000;
    uint private constant MAX_SWAP_MIN_SPREAD = 1000000;
    uint private constant MIN_SWAP_MAX_SPREAD = 1000000;
    uint private constant MIN_SWAP_MIN_VOLUME = 1 ether / 1000000;
    uint private constant MAX_SWAP_MIN_VOLUME = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_VOLUME = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_TICK_SIZE = 1 wei;
    uint private constant MAX_SWAP_MIN_TICK_SIZE = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_TICK_SIZE = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_ORDER_SIZE = 1 ether / 1000000;
    uint private constant MAX_SWAP_MIN_ORDER_SIZE = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_ORDER_SIZE = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_CANCEL_TIME = 1 minutes;
    uint private constant MAX_SWAP_MIN_CANCEL_TIME = 1 days;
    uint private constant MIN_SWAP_MAX_CANCEL_TIME = 1 days;
    uint private constant MIN_SWAP_MIN_FILL_TIME = 1 seconds;
    uint private constant MAX_SWAP_MIN_FILL_TIME = 1 hours;
    uint private constant MIN_SWAP_MAX_FILL_TIME = 1 hours;
    uint private constant MIN_SWAP_MIN_FILL_AMOUNT = 1 ether / 1000000;
    uint private constant MAX_SWAP_MIN_FILL_AMOUNT = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_FILL_AMOUNT = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_FILL_PRICE = 1 wei;
    uint private constant MAX_SWAP_MIN_FILL_PRICE = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_FILL_PRICE = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_FILL_SLIPPAGE = 10000;
    uint private constant MAX_SWAP_MIN_FILL_SLIPPAGE = 1000000;
    uint private constant MIN_SWAP_MAX_FILL_SLIPPAGE = 1000000;
    uint private constant MIN_SWAP_MIN_FILL_VOLUME = 1 ether / 1000000;
    uint private constant MAX_SWAP_MIN_FILL_VOLUME = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_FILL_VOLUME = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_FILL_TICK_SIZE = 1 wei;
    uint private constant MAX_SWAP_MIN_FILL_TICK_SIZE = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_FILL_TICK_SIZE = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_FILL_ORDER_SIZE = 1 ether / 1000000;
    uint private constant MAX_SWAP_MIN_FILL_ORDER_SIZE = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_FILL_ORDER_SIZE = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_FILL_CANCEL_TIME = 1 minutes;
    uint private constant MAX_SWAP_MIN_FILL_CANCEL_TIME = 1 days;
    uint private constant MIN_SWAP_MAX_FILL_CANCEL_TIME = 1 days;
    uint private constant MIN_SWAP_MIN_FILL_FILL_TIME = 1 seconds;
    uint private constant MAX_SWAP_MIN_FILL_FILL_TIME = 1 hours;
    uint private constant MIN_SWAP_MAX_FILL_FILL_TIME = 1 hours;
    uint private constant MIN_SWAP_MIN_FILL_FILL_AMOUNT = 1 ether / 1000000;
    uint private constant MAX_SWAP_MIN_FILL_FILL_AMOUNT = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_FILL_FILL_AMOUNT = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_FILL_FILL_PRICE = 1 wei;
    uint private constant MAX_SWAP_MIN_FILL_FILL_PRICE = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_FILL_FILL_PRICE = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_FILL_FILL_SLIPPAGE = 10000;
    uint private constant MAX_SWAP_MIN_FILL_FILL_SLIPPAGE = 1000000;
    uint private constant MIN_SWAP_MAX_FILL_FILL_SLIPPAGE = 1000000;
    uint private constant MIN_SWAP_MIN_FILL_FILL_VOLUME = 1 ether / 1000000;
    uint private constant MAX_SWAP_MIN_FILL_FILL_VOLUME = 1 ether / 1000;
    uint private constant MIN_SWAP_MAX_FILL_FILL_VOLUME = 1 ether / 1000;
    uint private constant MIN_SWAP_MIN_FILL_FILL_TICK_SIZE = 1 wei;
    uint private constant MAX_SWAP_MIN_FILL_FILL_TICK_SIZE = 1 ether / 1000;

    function getCapital(IERC20 token, uint amount) external {
        require(token.balanceOf(msg.sender) >= amount, "balance too small");
        if (!token.transfer(address(this), amount)) revert("transfer failed");
    }
    function _last_create_address() external view returns (address) {
        return address(uint160(_margin_last_create));
    }
    function getMarginAddress(address user) external view returns (address marginAddress) {
        bytes32 salt = keccak256(
            abi.encodePacked(
                "margin",
                user,
                address(this),
                marginRatio,
                leverage
            )
        );
        marginAddress = createClone(ETH_ADDRESS, salt);
    }
    function createClone(address target, bytes32 salt) internal returns (address result) {
        bytes20 targetBytes = bytes20(target);

        assembly {
            let ptr := mload(0x40)
            mstore(ptr, 0x3d60228b57fd5bf3000000000000000000000000000000000000000000009003f3)
            mstore(add(ptr, 20), targetBytes)
            mstore(add(ptr, 40), 0x5af43d82803e903d91602b070290e4e27ac865380e9b02ee68bce6c7d53d9dd4)
            sstore(salt, 0)
            result := create2(0, ptr, 55, salt)
        }
    }
    function isMarginSetup(address _marginAddress) external view returns (bool) {
        return marginSetup(_marginAddress).isSetup();
    }
    function marginSetup(address _marginAddress) internal pure returns (marginSetup memory) {
        return abi.decode(
            keccak256(
                abi.encodePacked(
                    type(MarginSetup).creationCode,
                    abi.encode(_marginAddress),
                    address(this),
                    MIN_MARGIN_RATIO,
                    MAX_MARGIN_RATIO
                )
            ),
            (MarginSetup)
        );
    }
    function managerPropose(address _manager) external {
        require(msg.sender ^ owner == 0, "only owner can propose new manager");
        manager = _manager;
    }
    function managerSet() external {
        require(msg.sender == _manager());
        _setManager(_msgSender());
    }
    function _msgSender() internal view returns (address payable) {
        return msg.sender;
    }
    function _manager() internal view returns (address) {
        return _managerAddress;
    }
    function _setManager(address newManager) internal {
        _managerAddress = newManager;
    }
    function () external payable {}
}


// dropped 1 malformed fragment(s) from the model output
