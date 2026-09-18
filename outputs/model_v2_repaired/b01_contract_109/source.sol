pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Decompiled {


    function renounceOwnership() public {
        require(msg.sender == owner);
        emit OwnershipRenounced(owner);
        owner = address(0);
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function darknodeRegistry() public view returns (DarknodeRegistryInterface) {
        return DarknodeRegistryInterface(darknodeRegistryAddress);
    }
    function updateDarknodeRegistry(address _darknodeRegistryAddress) public {
        require(msg.sender == owner);

        emit DarknodeRegistryUpdated(_darknodeRegistryAddress);

        darknodeRegistry = _darknodeRegistryAddress;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function ETHEREUM() public pure returns (address) {
        return address(0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE);
    }
    function VERSION() public view returns (string) {
        return version;
    }
    function darknodeBalances(address _darknode, address _token) public view returns (uint256) {
        return balances[_darknode][_token];
    }
}

// dropped 3 malformed fragment(s) from the model output
