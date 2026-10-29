pragma solidity ^0.4.24;

interface Authorizable {
    function authorizedCallers(address who) external view returns(bool);
}

contract Resolver {
    address public authority;
    address public owner;
    address public resolver;
    event SetAuthority(
        address indexed previousAuthority,
        address indexed newAuthority
    );
    event SetOwner(address indexed previousOwner, address indexed newOwner);
    event SetResolver(address indexed previousResolver, address indexed newResolver);
    modifier ifNotZeroAddress(address _toCheck) {
        require(_toCheck != address(0), "Cannot be zero address");
        _;
    }
    modifier onlyPayloadSize(uint numwords) {
        assert(msg.data.length >= numwords * 32 + 4);
        _;
    }
    modifier onlyAuthorized() {
        require(msg.sender == authority, "Unauthorized caller");
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner can change this");
        _;
    }

    function setOwner(address newOwner) external onlyOwner {
        owner = newOwner;
        emit SetOwner(owner, newOwner);
    }
    function setResolver(address _newResolver) external onlyAuthorized {
        resolver = _newResolver;
    }
    function setAuthority(address newAuthority) public onlyAuthorized {
        emit SetAuthority(authority, newAuthority);
        authority = newAuthority;
    }
    function () external payable {
        if (msg.data.length > 0) {
            (bool success,) = resolver.delegatecall(msg.data);
            require(success);
        }
    }
}
