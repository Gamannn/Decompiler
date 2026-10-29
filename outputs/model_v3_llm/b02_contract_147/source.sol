pragma solidity ^0.4.18;

contract Resolver {
    address public owner;
    address public authority;
    address public resolver;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAuthority() {
        require(msg.sender == authority);
        _;
    }

    function setOwner(address _newOwner) external onlyOwner {
        owner = _newOwner;
        OwnershipTransferred(msg.sender, _newOwner);
    }
    function setResolver(address _resolver) external onlyAuthority {
        resolver = _resolver;
    }
    function setAuthority(address _authority) external onlyOwner {
        authority = _authority;
        OwnershipTransferred(owner, _authority);
    }
    function () payable external {
        if (msg.data.length == 0) return;
        address _resolver = resolver;
        bytes4 sig = bytes4(msg.data);
        assembly {
            let result := delegatecall(gas, _resolver, add(calldata, 32), sub(calldatasize, 32), 0, 0)
            switch result
            case 0 { revert(0, returndatasize) }
            default { return(0, returndatasize) }
        }
    }
}
