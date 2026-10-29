pragma solidity ^0.5.10;

contract Margin {
    address payable private owner;
    uint256 constant MAX_UINT = 2 ** 256 - 1;
    mapping(address => bool) public isMarginSetup;
    mapping(address => address payable) public getMarginAddress;
    mapping(address => mapping(uint256 => uint256)) public getCapital;
    address payable public _last_create_address;
    event MarginCreated(
        address indexed margin,
        address indexed owner
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function setupMargin()
        public
        returns (address payable)
    {
        address payable margin = address(
            new MarginImplementation(
                msg.sender,
                address(this),
                getCapital[msg.sender][MAX_UINT],
                getCapital[msg.sender][MAX_UINT + 1]
            )
        );

        _last_create_address = margin;
        isMarginSetup[margin] = true;

        return margin;
    }
    function managerPropose(address payable new_owner) external onlyOwner {
        owner = new_owner;
    }
    function managerSet() external {
        require(_last_create_address != msg.sender, "managerSet: sender must be different from last create address");
        isMarginSetup[_last_create_address] = false;
        isMarginSetup[msg.sender] = true;
        owner = _last_create_address;
    }
    function () external payable {}
}

