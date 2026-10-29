pragma solidity ^0.5.10;

library SafeMath {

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

contract Decompiled {


    function getCapital(IERC20 token, uint amount) external payable {
        _getCapital(token, amount);
    }
    function _getCapital(IERC20 token, uint amount) internal {
        require(msg.sender.balance >= amount);
        if (!token.transferFrom(msg.sender, address(this), amount)) revert();
        if (amount != 0 && !token.transfer(msg.sender, amount)) revert();
    }
    function _last_create_address() external view returns (address) {
        return address(this);
    }
    function getMarginAddress(address _owner) external view returns (address marginAddress) {
        return _getMarginAddress(_owner);
    }
    function isMarginSetup(address _marginAddress) external view returns (bool isSetup) {
        return _isMarginSetup(_marginAddress);
    }
    function managerPropose(address _manager) external {
        if (_msgSender() != owner()) revert();
        manager_ = _manager;
    }
    function _getMarginAddress(address _owner) internal view returns (address marginAddress) {
        marginAddress = address(
            uint160(
                uint256(
                    keccak256(
                        abi.encodePacked(
                            hex"faf",
                            this,
                            _owner,
                            marginRatio_,
                            leverage_
                        )
                    )
                ) & 0xffffffffff
            )
        );
    }
    function _isMarginSetup(address _marginAddress) internal view returns (bool isSetup) {
        return _marginAddress.code.length > 0;
    }
    function _msgSender() internal view returns (address payable sender) {
        return msg.sender;
    }
    function managerSet() external {
        require(msg.sender == _manager);

        _manager = _next_manager;
        _next_manager = address(0);
    }
}


// dropped 2 malformed fragment(s) from the model output
