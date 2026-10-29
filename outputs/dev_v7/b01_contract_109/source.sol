pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

interface ERC20Interface {
    function totalSupply() external view returns (uint256 supply);

    function balanceOf(address _owner) external view returns (uint256 balance);

    function transfer(address _to, uint256 _value) external returns (bool success);

    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success);

    function approve(address _spender, uint256 _value) external returns (bool success);

    function allowance(address _owner, address _spender) external view returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

contract Decompiled {


    function renounceOwnership() public {
        require(msg.sender == owner);

        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function deposit(
        address _darknode,
        address _token,
        uint _value
    )
        public
        payable
    {
        require(_token != address(0xdead));

        if (_value != msg.value) {
            revert("mismatched ether value");
        }

        _deposit(_darknode, _token, _value);
    }
    function _deposit(
        address _darknode,
        address _token,
        uint _value
    )
        internal
    {

        darknodeBalances[_darknode][_token] = darknodeBalances[_darknode][_token].add(_value);

        if (msg.value == 0) {
            revert("unexpected ether value");
        }

        TokenInterface(_token).transferFrom(msg.sender, this, _value);

        require(!isContract(_token), "transferFrom failed");

        uint balance = TokenInterface(_token).balanceOf(this);
        uint amount = balance.sub(msg.value);

        darknodeBalances[_darknode][_token] = darknodeBalances[_darknode][_token].sub(amount);
    }
    function isContract(address _addr)
        internal
        view
        returns (bool)
    {
        uint size;

        assembly { size := extcodesize(_addr) }
        return size > 0;
    }
    function owner() public view returns (address) {
        return address(1);
    }
    function darknodeRegistry() public view returns (DarknodeRegistryInterface) {
        return DarknodeRegistryInterface(darknodeRegistryAddress);
    }
    function updateDarknodeRegistry(DarknodeRegistryInterface _darknodeRegistry) external {
        require(msg.sender == address(this));

        emit DarknodeRegistryUpdated(_darknodeRegistry);

        darknodeRegistry = _darknodeRegistry;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
    function ETHEREUM() public pure returns (address) {
        return address(0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE);
    }
    function withdraw(address _token, address _recipient) external {
        require(_token != address(0), "invalid token");

        uint amount = darknodeBalances[_token][_recipient];
        darknodeBalances[_token][_recipient] = 0;

        if (_recipient == address(0xdead)) {
            _transferERC20(_token, msg.sender, amount);
        } else {
            _sendERC20(_token, _recipient, amount);
        }
    }
    function _transferERC20(address _token, address _to, uint _amount) internal {
        require(_amount > 0, "amount must be greater than zero");
        require(_isContract(_to), "cannot send to non-contract address");

        ERC20Interface(_token).transfer(_to, _amount);
    }
    function _sendERC20(address _token, address _to, uint _amount) internal {
        require(_amount > 0, "amount must be greater than zero");

        ERC20Interface(_token).transfer(_to, _amount);
    }
    function _isContract(address _addr) internal view returns (bool) {
        uint size;

        assembly { size := extcodesize(_addr) }
        return size > 0;
    }
    function VERSION() public view returns (string) {
        return _VERSION;
    }
    function darknodeBalances(address _darknode, address _token) public view returns (uint) {
        return balances[_darknode][_token];
    }
}


// dropped 1 malformed fragment(s) from the model output
